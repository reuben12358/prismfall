"""Hard is roles, not numbers (Gemini's ruling, REVIEW 71.5, PF-58; Claude, 2026-12-27).

Every Hard boss sheet does at least one job its Standard twin doesn't, or does it on one more Pokemon: hazards, removal, screens, setup
denial, or a pivot. A level, an IV or an EV isn't a job. Late bosses' EVs are placed (Hard), not the engine's flat default.

    python3 -I tools/audit/hard_roles.py            every fight, its jobs on both
    python3 -I tools/audit/hard_roles.py --check    fails on a Hard sheet with nothing new that isn't on the waiting list below
    python3 -I tools/audit/hard_roles.py --write    after a pass: the waiting list may only get shorter
    python3 -I tools/audit/hard_roles.py --doc      design/HARD_ROLES.md, from the sheets and design/benchmarks/boss_winrates.json
    python3 -I tools/audit/hard_roles.py --merge F  fold a run's winrates.json (tools/harness/run_winrates.rb, PRISM_OUT) into the benchmark; the
                                                    fights and modes it has replace the ones there, the rest stay

The fights are the ones this story really has. Core 104's Wardens and Bosses 126's story aces have the numbers' side (bars).
"""
import json
import os
import re
import sys

KIT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OLD = os.path.join(KIT, 'tools', 'audit', 'hard_roles_waiting.txt')
JOBS = {
    'hazards': 'STEALTHROCK SPIKES TOXICSPIKES STICKYWEB STONEAXE CEASELESSEDGE',
    'removal': 'RAPIDSPIN DEFOG TIDYUP MORTALSPIN COURTCHANGE',
    'screens': 'REFLECT LIGHTSCREEN AURORAVEIL',
    'denial': 'HAZE CLEARSMOG TAUNT ENCORE ROAR WHIRLWIND DRAGONTAIL CIRCLETHROW TOPSYTURVY TRICK SWITCHEROO DISABLE PERISHSONG YAWN SPECTRALTHIEF HEARTSWAP QUASH FREEZYFROST',
    'pivot': 'UTURN VOLTSWITCH FLIPTURN PARTINGSHOT TELEPORT BATONPASS SHEDTAIL CHILLYRECEPTION',
}
JOB_OF = {m: j for j, ms in JOBS.items() for m in ms.split()}
DENIES = {'UNAWARE'}                                     # an ability that does the job by itself
HOLDS = {'EJECTBUTTON': 'pivot', 'EJECTPACK': 'pivot', 'REDCARD': 'denial'}      # and items that do

# [trainer type, name, the Standard versions this story uses, what it is]
LIVE = [
    ('LEADER_DORIAN', 'Dorian', [0], 'Gym 1'), ('LEADER_TAMSIN', 'Tamsin', [0], 'Gym 2'), ('LEADER_MARISOL', 'Marisol', [0], 'Gym 3'), ('LEADER_ROOK', 'Rook', [0], 'Gym 4'),
    ('LEADER_SAHAR', 'Sahar', [0], 'Gym 5'), ('LEADER_CORVIN', 'Corvin', [0], 'Gym 6'), ('LEADER_BRANN', 'Brann', [0], 'Gym 7'), ('LEADER_KAITO', 'Kaito', [0], 'Gym 8'),
    ('LEADER_JUNO', 'Juno', [30, 31, 32], 'Gym 9'), ('LEADER_ANJA', 'Anja', [0], 'Gym 10'), ('LEADER_ODESSA', 'Odessa', [0], 'Gym 11'), ('LEADER_ILSA', 'Ilsa', [0], 'Gym 12'),
    ('LEADER_BASTIAN', 'Bastian', [0], 'Gym 13'), ('LEADER_YSOLDE', 'Ysolde', [0], 'Gym 14'), ('LEADER_MAGNUS', 'Magnus', [0], 'Gym 15'), ('LEADER_NYX', 'Nyx', [0], 'Gym 16'),
    ('LEADER_CELESTINE', 'Celestine', [0], 'Gym 17'), ('LEADER_SIGRUN', 'Sigrun', [0], 'Gym 18'),
    # Acts II to V: the rivals and the villains (Bosses 126)
    ('RIVAL_ROMAN', 'Roman', [1, 2, 3, 4, 5, 6], 'Roman'), ('RIVAL_JUNO', 'Juno', [6, 7, 8], 'Juno'), ('FIXER_VEX', 'Vex', [2, 3, 4, 5], 'Vex'),
    ('RADICAL_DARO', 'Daro', [1], 'Ch7'), ('COMMANDER_HOLLIS', 'Hollis', [1, 2, 3, 4], 'Hollis'), ('RIVAL_TESSA', 'Tessa', [2, 3, 4], 'Tessa'), ('RIVAL_MILA', 'Mila', [2, 4], 'Mila'),
    ('RIVAL_REID', 'Reid', [4, 6], 'Reid'), ('DOCTOR_SOLIS', 'Dr. Solis', [1, 2, 3], 'Dr. Solis'), ('FIXER_ILANA', 'Ilana', [1, 2, 3, 4, 5], 'Ilana'),
    ('ASHKAAR_OFFICER', 'Ember-Marshal Kael', [0], 'Ch18'), ('ISENMAR_OFFICER', 'Flood-Marshal Yrsa', [0], 'Ch18'), ('CAPTAIN_ASTRID', 'Astrid', [2], 'Ruin Ch19'),
    ('CHAMPION_HARLAN', 'Harlan', [1, 2], 'Ch19'), ('DIRECTOR_ORIN', 'Orin', [1, 2], 'Ch20'), ('LEADER_MAGNUS', 'Magnus', [50], 'Ch15 beside Hollis'),
    # the Wardens' last stands on the Ruin Route (Core 038)
    ('LEADER_BASTIAN', 'Bastian', [96], 'Ruin'), ('LEADER_YSOLDE', 'Ysolde', [96], 'Ruin'), ('LEADER_TAMSIN', 'Tamsin', [96], 'Ruin'), ('RIVAL_JUNO', 'Juno', [96], 'Ruin'),
    ('LEADER_DORIAN', 'Dorian', [96], 'Ruin'), ('LEADER_KAITO', 'Kaito', [96], 'Ruin'),
    # everybody the Festival can send (Core 082; in the final they bring the Hard team on Standard too), and the Wardens again after the story
    *[('LEADER_' + n.upper(), n, [95, 98], 'Festival') for n in ('Dorian', 'Tamsin', 'Marisol', 'Rook', 'Sahar', 'Corvin', 'Brann', 'Kaito', 'Anja', 'Odessa', 'Ilsa', 'Bastian', 'Ysolde', 'Magnus',
                                                                 'Nyx', 'Celestine', 'Sigrun')],
    *[('RIVAL_' + n.upper(), n, [95], 'Festival') for n in ('Juno', 'Tessa', 'Mila', 'Roman', 'Reid')],
    ('BROKER_MAREN', 'Maren', [95], 'Festival'), ('RADICAL_DARO', 'Daro', [95], 'Festival'), ('LARCH', 'Larch', [95], 'Festival'), ('CAPTAIN_ASTRID', 'Astrid', [1], 'Festival'),
    # the post-game's Unseen Quorum
    ('QUORUM_CALISTA', 'Calista', [1, 2, 3, 4], 'Quorum'), ('QUORUM_SOREN', 'Kellen', [1, 2, 3, 4, 5], 'Quorum'), ('QUORUM_LYRA', 'Mireya', [1, 2, 3], 'Quorum'),
    ('QUORUM_DAX', 'Dax', [1, 2, 3, 4, 5], 'Quorum'), ('QUORUM_ROWE', 'Falk', [1, 2, 3], 'Quorum'), ('DIRECTORATE_RECON', 'Halstead', [1], 'Quorum'), ('SCIENTIST', 'Verity', [1], 'Quorum'),
    ('WARDGUARD', 'Borin', [1], 'Quorum'),
    # the cairn in Chapter 19 (Bosses 125); 1 is the Ruin route's
    ('TRIO_KEEPER', 'Knowledge', [0, 1], 'Ch19'), ('TRIO_KEEPER', 'Emotion', [0, 1], 'Ch19'), ('TRIO_KEEPER', 'Willpower', [0, 1], 'Ch19'),
    ('ASHKAAR_OFFICER', 'Ember-Marshal Kael', [95], 'Festival'), ('ISENMAR_OFFICER', 'Flood-Marshal Yrsa', [95], 'Festival'),
]


def sheets():
    t = open(os.path.join(KIT, 'pbs', 'trainers.txt'), encoding='utf-8').read()
    out = {}
    for b in re.split(r'\n(?=\[)', t):
        m = re.match(r'\[([A-Z_0-9]+),([^,\]]+)(?:,(\d+))?\]', b)
        if not m:
            continue
        mons = []
        for p in re.split(r'\n(?=Pokemon\s*=)', b)[1:]:
            g = lambda k, d='': (re.search(r'^\s*%s = (.*)$' % k, p, re.M) or [None, d])[1].strip()
            mons.append({'sp': re.match(r'Pokemon = (\w+)', p)[1], 'moves': g('Moves').split(','), 'ability': g('Ability'), 'item': g('Item'), 'ev': g('EV')})
        out[(m[1], m[2], int(m[3] or 0))] = mons
    return out


def jobs(team):
    """{job: how many of the team do it}"""
    n = {}
    for mon in team:
        does = {JOB_OF[m] for m in mon['moves'] if m in JOB_OF}
        if mon['ability'] in DENIES:
            does.add('denial')
        if mon['item'] in HOLDS:
            does.add(HOLDS[mon['item']])
        for j in does:
            n[j] = n.get(j, 0) + 1
    return n


def fights():
    S = sheets()
    for tt, nm, vs, what in LIVE:
        for v in vs:
            a, b = S.get((tt, nm, v)), S.get((tt, nm, v + 100))
            yield (tt, nm, v), what, a, b


def nothing_new():
    out = []
    for key, what, a, b in fights():
        name = '%s,%s,%d' % key
        if a is None:
            sys.exit('hard_roles: FAIL there is no [%s]' % name)
        if b is None:
            out.append(name)                                   # Hard fights the Standard team
            continue
        ja, jb = jobs(a), jobs(b)
        if not any(n > ja.get(j, 0) for j, n in jb.items()):
            out.append(name)
    return out


# which win-rate cell a sheet is measured in
CELL = {('LEADER_%s' % n.upper(), n, v): 'G%d' % g for g, (n, v) in enumerate([
    ('Dorian', 0), ('Tamsin', 0), ('Marisol', 0), ('Rook', 0), ('Sahar', 0), ('Corvin', 0), ('Brann', 0), ('Kaito', 0), ('Juno', 30), ('Anja', 0), ('Odessa', 0), ('Ilsa', 0),
    ('Bastian', 0), ('Ysolde', 0), ('Magnus', 0), ('Nyx', 0), ('Celestine', 0), ('Sigrun', 0)], 1)}
CELL.update({
    ('RIVAL_ROMAN', 'Roman', 1): 'R5ROM', ('RIVAL_JUNO', 'Juno', 6): 'R6JUN', ('FIXER_VEX', 'Vex', 3): 'R6VEX', ('RADICAL_DARO', 'Daro', 1): 'R7DAR', ('COMMANDER_HOLLIS', 'Hollis', 1): 'R9HOL',
    ('RIVAL_ROMAN', 'Roman', 2): 'R9ROM', ('RIVAL_TESSA', 'Tessa', 2): 'R10TES', ('DOCTOR_SOLIS', 'Dr. Solis', 1): 'R11SOL', ('FIXER_ILANA', 'Ilana', 2): 'R13ILA', ('RIVAL_JUNO', 'Juno', 7): 'R14JUN',
    ('RIVAL_ROMAN', 'Roman', 3): 'R15ROM', ('COMMANDER_HOLLIS', 'Hollis', 2): 'R15HOLROM', ('RIVAL_ROMAN', 'Roman', 4): 'R15HOLROM', ('LEADER_MAGNUS', 'Magnus', 50): 'R15HOLMAG',
    ('RIVAL_ROMAN', 'Roman', 5): 'R16ROMTES', ('RIVAL_TESSA', 'Tessa', 3): 'R16ROMTES', ('RIVAL_REID', 'Reid', 4): 'R16REIMIL', ('RIVAL_MILA', 'Mila', 2): 'R16REIMIL', ('FIXER_VEX', 'Vex', 5): 'R16VEX',
    ('FIXER_ILANA', 'Ilana', 3): 'R17ILA_R', ('ASHKAAR_OFFICER', 'Ember-Marshal Kael', 0): 'R18KAEL', ('ISENMAR_OFFICER', 'Flood-Marshal Yrsa', 0): 'R18YRSA', ('RIVAL_JUNO', 'Juno', 8): 'R19JUN_R',
    ('CHAMPION_HARLAN', 'Harlan', 2): 'R19HAR_R', ('COMMANDER_HOLLIS', 'Hollis', 4): 'R19HOLAST_R', ('CAPTAIN_ASTRID', 'Astrid', 2): 'R19HOLAST_R', ('DOCTOR_SOLIS', 'Dr. Solis', 2): 'R20TAG',
    ('FIXER_ILANA', 'Ilana', 4): 'R20TAG', ('DOCTOR_SOLIS', 'Dr. Solis', 3): 'R20SOL', ('FIXER_ILANA', 'Ilana', 5): 'R20ILA', ('DIRECTOR_ORIN', 'Orin', 1): 'R20ORIN', ('DIRECTOR_ORIN', 'Orin', 2): 'R20ORIN_R',
    ('RIVAL_TESSA', 'Tessa', 4): 'R20TESMIL', ('RIVAL_MILA', 'Mila', 4): 'R20TESMIL', ('RIVAL_REID', 'Reid', 6): 'R20REIROM', ('RIVAL_ROMAN', 'Roman', 6): 'R20REIROM',
    ('LEADER_BASTIAN', 'Bastian', 96): 'RG1BAS_R', ('LEADER_YSOLDE', 'Ysolde', 96): 'RG2YSO_R', ('LEADER_TAMSIN', 'Tamsin', 96): 'RG4TAM_R', ('RIVAL_JUNO', 'Juno', 96): 'RG4JUN_R',
    ('LEADER_DORIAN', 'Dorian', 96): 'RG6DOR_R', ('LEADER_KAITO', 'Kaito', 96): 'RG6KAI_R'})
CELL.update({(tt, nm, vs[0]): 'FW_' + tt.split('_')[-1].replace('OFFICER', {'Ember-Marshal Kael': 'KAEL'}.get(nm, 'YRSA')) for tt, nm, vs, what in LIVE if what == 'Festival'})
CELL.update({('QUORUM_CALISTA', 'Calista', 1): 'PGQ1', ('QUORUM_SOREN', 'Kellen', 1): 'PGQ2', ('QUORUM_CALISTA', 'Calista', 2): 'PGQ3', ('QUORUM_LYRA', 'Mireya', 1): 'PGQ4', ('QUORUM_DAX', 'Dax', 1): 'PGQ5',
             ('QUORUM_DAX', 'Dax', 2): 'PGQ6', ('DIRECTORATE_RECON', 'Halstead', 1): 'PGQ7', ('SCIENTIST', 'Verity', 1): 'PGQ7', ('QUORUM_SOREN', 'Kellen', 2): 'PGQ8', ('QUORUM_SOREN', 'Kellen', 3): 'PGQ9',
             ('QUORUM_CALISTA', 'Calista', 3): 'PGQ10', ('QUORUM_LYRA', 'Mireya', 2): 'PGQ11', ('QUORUM_SOREN', 'Kellen', 4): 'PGQ12', ('QUORUM_DAX', 'Dax', 3): 'PGQ13', ('QUORUM_ROWE', 'Falk', 1): 'PGQ14',
             ('QUORUM_DAX', 'Dax', 4): 'PGQ15', ('QUORUM_LYRA', 'Mireya', 3): 'PGQ16', ('QUORUM_SOREN', 'Kellen', 5): 'PGQ17', ('QUORUM_CALISTA', 'Calista', 4): 'PGQ17', ('QUORUM_DAX', 'Dax', 5): 'PGQ18',
             ('WARDGUARD', 'Borin', 1): 'PGQ18', ('QUORUM_ROWE', 'Falk', 2): 'PGQ19', ('QUORUM_ROWE', 'Falk', 3): 'PGQ20', ('TRIO_KEEPER', 'Knowledge', 0): 'TRIO_KNOW', ('TRIO_KEEPER', 'Emotion', 0): 'TRIO_EMO',
             ('TRIO_KEEPER', 'Willpower', 0): 'TRIO_WILL', ('TRIO_KEEPER', 'Knowledge', 1): 'TRIO_KNOW_R', ('TRIO_KEEPER', 'Emotion', 1): 'TRIO_EMO_R', ('TRIO_KEEPER', 'Willpower', 1): 'TRIO_WILL_R'})
SAY = {'EJECTBUTTON': 'an Eject Button', 'EJECTPACK': 'an Eject Pack', 'REDCARD': 'a Red Card', 'UNAWARE': 'Unaware'}


def does(team):
    out = set()
    for mon in team:
        out |= {(mon['sp'], m) for m in mon['moves'] + [mon['item'], mon['ability']] if m in JOB_OF or m in HOLDS or m in DENIES}
    return out


def doc():
    data = json.load(open(os.path.join(KIT, 'design', 'benchmarks', 'boss_winrates.json'), encoding='utf-8'))
    pct = lambda c, m: '%d%%' % round(100.0 * c[m][0] / c[m][1]) if c and m in c else ''
    name = lambda m: SAY.get(m, {'STEALTHROCK': 'Stealth Rock', 'TOXICSPIKES': 'Toxic Spikes', 'STICKYWEB': 'Sticky Web', 'RAPIDSPIN': 'Rapid Spin', 'LIGHTSCREEN': 'Light Screen', 'AURORAVEIL': 'Aurora Veil',
                                  'CLEARSMOG': 'Clear Smog', 'DRAGONTAIL': 'Dragon Tail', 'PARTINGSHOT': 'Parting Shot', 'VOLTSWITCH': 'Volt Switch', 'UTURN': 'U-turn', 'FLIPTURN': 'Flip Turn', 'MORTALSPIN': 'Mortal Spin',
                                  'STONEAXE': 'Stone Axe'}.get(m, m.capitalize()))
    rows, fest, post = [], [], []
    for key, what, a, b in fights():
        cell = data['fights'].get(CELL.get(key, ''))
        new = sorted(does(b) - does(a))
        adds = ', '.join('%s: %s' % (sp.capitalize(), name(m)) for sp, m in new)
        if what == 'Festival':
            if key[2] == 98:                                     # the same Hard team as the Festival's, after the story
                continue
            final = data['fights'].get((CELL.get(key) or '').replace('FW_', 'FWF_'))
            fest.append('| %s | %s | %s | %s | %s |' % (key[1], pct(cell, 'STANDARD'), pct(cell, 'HARD'), pct(final, 'STANDARD'), adds))
            continue
        if what == 'Quorum':
            post.append('| #%s | %s | %s | %s | %s |' % (CELL[key][3:], key[1], pct(cell, 'STANDARD'), pct(cell, 'HARD'), adds))
            continue
        rows.append('| %s | %s | %s | %s | %s |' % (what if what.startswith(('Gym', 'Ch', 'Ruin')) else '', key[1] + (' (%d)' % key[2] if key[2] else ''), pct(cell, 'STANDARD'), pct(cell, 'HARD'), adds))
    text = '''# What Hard does that Standard doesn't

Generated by `tools/audit/hard_roles.py --doc` from `pbs/trainers.txt` and `design/benchmarks/boss_winrates.json` (%s). Don't edit it here.

The rule is Gemini's, for Reuben (REVIEW 71.5, `PF-58`): Hard is roles, not numbers. Every Hard boss team does at least one job its Standard
twin doesn't, or on one more Pokemon: hazards, removal, screens, setup denial, a pivot. `--check` holds it (the full run has it), and a
team's win rate on Hard is meant to be at or below its own on Standard for the same prepared player.

**The numbers** are wins out of 90 for a prepared team played by the engine's own AI, which plays worse than a person does. A prepared team
is what a save can really hold by then: Pokemon from `design/pokemon_by_badge.csv`, items and TMs from `road_kit.json`. (Until 2026-12-27
the Pokemon came from the old story's list, so every win rate written before that day was measured with Pokemon the player can't have
yet, or can't have at all: Gyarados before Gym 1. Don't compare them with these.) A pair of names shares the cell of the fight they share.
Fights that only the Ruin route has are fought by its rules (Bosses 134). On Hard you can't use the Bag, and the test's player is better off for it
(it stops healing and hits), so two teams with the same six can come out a few points easier on Hard here. They aren't for a person.

| Where | Who (sheet) | Standard | Hard | What Hard adds |
|---|---|---|---|---|
%s

The three teams of The Eighteen: %s. The Eighteenth Door, both fights on one team: %s.

## The Festival

Sixty fights a cell, thirty for the final. The first three rounds as they come on each difficulty, and the final on Standard, where they bring the Hard team and a
third bar. Harlan's is his own (Ch19 above).

| Who | Standard | Hard | the final, Standard | What Hard adds |
|---|---|---|---|---|
%s

## The Unseen Quorum, after the story

Thirty fights a cell, at the cap of 100.

| | Who | Standard | Hard | What Hard adds |
|---|---|---|---|---|
%s
''' % (data['date'], '\n'.join(rows), ', '.join('%s %s / %s' % (n, pct(data['fights'][k], 'STANDARD'), pct(data['fights'][k], 'HARD')) for n, k in (('the Tide', 'E18_TIDE'), ('the Eclipse', 'E18_ECLIPSE'), ('the Dawn', 'E18_DAWN'))),
       '%s / %s' % (pct(data['fights']['R20DOOR'], 'STANDARD'), pct(data['fights']['R20DOOR'], 'HARD')), '\n'.join(fest), '\n'.join(sorted(post, key=lambda r: int(re.match(r'\| #(\d+)', r)[1]))))
    open(os.path.join(KIT, 'design', 'HARD_ROLES.md'), 'w', encoding='utf-8').write(text)
    print('design/HARD_ROLES.md: %d teams' % (len(rows) + len(fest) + len(post)))


def merge(files):
    p = os.path.join(KIT, 'design', 'benchmarks', 'boss_winrates.json')
    data = json.load(open(p, encoding='utf-8'))
    for f in files:
        new = {}
        for r in json.load(open(f, encoding='utf-8')):
            w = new.setdefault((r['fight'], r['label'], r['mode']), [0, 0])
            w[0] += r['wins']
            w[1] += r['runs']
        for (k, label, mode), w in new.items():
            data['fights'].setdefault(k, {})['label'] = label
            data['fights'][k][mode] = w
        print('%s: %d cells' % (f, len(new)))
    json.dump(data, open(p, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)


def main():
    if '--doc' in sys.argv:
        return doc()
    if '--merge' in sys.argv:
        return merge(sys.argv[sys.argv.index('--merge') + 1:])
    bad = nothing_new()
    old = open(OLD, encoding='utf-8').read().split('\n') if os.path.exists(OLD) else []
    old = [x for x in old if x and not x.startswith('#')]
    if '--write' in sys.argv:
        if old and set(bad) - set(old):
            sys.exit('hard_roles: FAIL the waiting list may only get shorter: %s' % sorted(set(bad) - set(old)))
        with open(OLD, 'w', encoding='utf-8') as f:
            f.write('# Hard sheets that still do nothing their Standard twin doesn\'t (tools/audit/hard_roles.py --write). It may only get shorter.\n')
            f.write('\n'.join(bad) + '\n')
    elif '--check' in sys.argv:
        new = [x for x in bad if x not in old]
        done = [x for x in old if x not in bad]
        if new:
            sys.exit('hard_roles: FAIL Hard does nothing Standard doesn\'t: %s' % ', '.join(new))
        if done:
            sys.exit('hard_roles: FAIL these are done, run --write: %s' % ', '.join(done))
    else:
        for (tt, nm, v), what, a, b in fights():
            say = lambda t: ' '.join('%s%s' % (j, '' if n == 1 else ' x%d' % n) for j, n in sorted(jobs(t).items())) or '-'
            flag = 'WAITING' if '%s,%s,%d' % (tt, nm, v) in bad else ''
            print('%-22s %-20s %3d  std: %-46s hard: %-46s %s' % (what, nm, v, say(a), say(b) if b else 'the Standard team', flag))
    n = sum(1 for _ in fights())
    print('hard_roles: ok (%d boss sheets, %d where Hard does nothing new%s)' % (n, len(bad), ', all waiting' if bad else ''))


if __name__ == '__main__':
    main()
