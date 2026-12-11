#!/usr/bin/env python3
"""Which animation does the engine play for each move?

    python3 -I tools/audit_move_anims.py [--game DIR] [--md OUT.md] [--json OUT.json]

Elite Battle DX picks a move's animation in this order (Animation Core Legacy.rb, Battle::Scene#pbAnimation):
  1. the move's own animation (EliteBattle.defineMoveAnimation(:ID), or an alias made with copyMoveAnimation)
  2. a generic one for the move's type and category, from PBS/EBDX/animationmap.txt (allOpposing / nonUser by target,
     multiHitMove for multi-hit moves, else physicalMove / specialMove / statusMove)
  3. Tackle.
This reads the plugin code and the PBS as text (it runs nothing) and reports, for every move in the PBS, which of the
three it gets, and flags the combinations that look wrong on screen:
  TACKLE      nothing matched: the user tackles the target, whatever the move is
  SELF-ATTACK a status move that targets the user or a side, played with an animation that is an attack on a foe
  STATUS-MISFIT a status move played with its type's generic status animation, which is another move's
  ORPHAN      an animation defined for an ID that is no move (a renamed or misspelled move)
It also lists the sound names the animation code plays that the game does not ship (they play silent) and which of
them the wiring file points at a sound that is shipped.
The wiring that fixes them is plugins/Prismfall EBDX Bridge/016_Bridge_MoveAnimWiring.rb; with it loaded the audit
reads those aliases as well.
"""
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def arg(flag, default=None):
    return sys.argv[sys.argv.index(flag) + 1] if flag in sys.argv else default


GAME = arg('--game', '/home/claude/run_intro/game')


def read_pbs(path):
    """PBS sections -> {id: {key: value}} in file order."""
    out, cur = {}, None
    if not os.path.exists(path):
        return out
    for line in open(path, encoding='utf-8-sig', errors='replace'):
        line = line.split('#')[0].strip() if not line.lstrip().startswith('[') else line.strip()
        if not line:
            continue
        m = re.match(r'^\[(.+?)\]', line)
        if m:
            cur = out.setdefault(m.group(1).strip(), {})
        elif cur is not None and '=' in line:
            k, v = line.split('=', 1)
            cur[k.strip()] = v.strip()
    return out


def moves():
    data = {}
    for f in ['moves.txt', 'moves_Gen_9_Pack.txt', 'moves_zpower.txt']:
        p = os.path.join(GAME, 'PBS', f)
        if f == 'moves_zpower.txt' and os.path.exists(os.path.join(ROOT, 'pbs', f)):
            p = os.path.join(ROOT, 'pbs', f)
        for k, v in read_pbs(p).items():
            v['_file'] = f
            data[k] = v
    return data


def source_patches():
    """The line replacements ~Prismfall Base Fixes makes in base-project plugin files as they are evaluated
    (PRISMFALL_SOURCE_PATCHES): [(file name ending, line regex, replacement)]. The audit reads the base the way
    the game runs it."""
    out = []
    for f in sorted(glob.glob(os.path.join(ROOT, 'plugins', '~Prismfall Base Fixes', '*.rb'))):
        src = open(f, encoding='utf-8', errors='replace').read()
        for m in re.finditer(r':file\s*=>\s*"([^"]+)"\s*,\s*:line\s*=>\s*/(.+?)/\s*,\s*:with\s*=>\s*"([^"]*)"', src, re.S):
            out.append((m.group(1), m.group(2), m.group(3)))
    return out


def animations():
    """Defined animation IDs, aliases {id: source}, and where each is defined. Files are read in load order and a
    later definition of the same ID replaces an earlier one, as in the engine."""
    defined, alias = {}, {}
    patches = source_patches()
    dirs = [os.path.join(GAME, 'Plugins', 'Elite Battle DX'), os.path.join(ROOT, 'plugins')]
    files = []
    for d in dirs:
        for base, _dirs, names in os.walk(d, followlinks=True):
            files += [os.path.join(base, n) for n in names if n.endswith('.rb')]
    for f in sorted(files):
        src = open(f, encoding='utf-8', errors='replace').read()
        for name, line, repl in patches:
            if f.endswith(name):
                src = re.sub(line, lambda _m: repl, src, count=1, flags=re.M)
        for m in re.finditer(r'EliteBattle\.defineMoveAnimation\(:([A-Z0-9_]+)(\s*,\s*:([A-Z0-9_]+))?', src):
            if m.group(3):                       # species-specific: not the move's general animation
                continue
            defined[m.group(1)] = os.path.relpath(f, GAME if f.startswith(GAME) else ROOT)
        for m in re.finditer(r'EliteBattle\.copyMoveAnimation\(([^)]*)\)', src, re.S):
            ids = re.findall(r':([A-Z0-9_]+)', m.group(1))
            for k in ids[1:]:
                alias[k] = ids[0]
        # the bridge's wiring table: WIRING = { :SOURCE => [:MOVE, ...] } or %i[...] lists
        for m in re.finditer(r'^\s*:([A-Z0-9_]+)\s*=>\s*(%i\[([^\]]*)\]|\[([^\]]*)\])', src, re.M):
            if 'MoveAnimWiring' not in f:
                continue
            body = m.group(3) if m.group(3) is not None else m.group(4)
            for k in re.findall(r'[A-Z][A-Z0-9_]+', body):
                alias[k] = m.group(1)
    return defined, alias


def anim_map():
    out = {}
    for typ, kv in read_pbs(os.path.join(GAME, 'PBS', 'EBDX', 'animationmap.txt')).items():
        out[typ] = {k: v for k, v in kv.items() if not k.startswith('_')}
    # the bridge fills the holes: TYPE_ANIM_DEFAULTS = { :FAIRY => { :physical => :PLAYROUGH, ... } }
    names = {'physical': 'physicalMove', 'special': 'specialMove', 'status': 'statusMove', 'multihit': 'multiHitMove',
             'allOpp': 'allOpposing', 'nonUsr': 'nonUser'}
    for f in glob.glob(os.path.join(ROOT, 'plugins', '*', '*MoveAnimWiring*.rb')):
        src = open(f, encoding='utf-8').read()
        blk = re.search(r'TYPE_ANIM_DEFAULTS\s*=\s*\{(.*?)\n  \}', src, re.S)
        for m in re.finditer(r':([A-Z]+)\s*=>\s*\{([^}]*)\}', blk.group(1) if blk else ''):
            for k, v in re.findall(r':(\w+)\s*=>\s*:([A-Z0-9_]+)', m.group(2)):
                out.setdefault(m.group(1), {}).setdefault(names[k], v)
    return out


SELF_TARGETS = {'User', 'UserSide', 'UserAndAllies', 'NearAlly', 'UserOrNearAlly', 'AllAllies', 'BothSides', 'None',
                'FoeSide'}


def resolve(mid, mv, defined, alias, amap):
    """-> (how, animation actually played)"""
    if mid in defined:
        return 'own', mid
    if mid in alias:
        src = alias[mid]
        return ('alias', src) if src in defined else ('alias-broken', src)
    typ = mv.get('Type', 'NORMAL')
    cat = mv.get('Category', 'Status')
    tgt = mv.get('Target', 'NearOther')
    fn = mv.get('FunctionCode', '')
    m = amap.get(typ, {})
    multi = fn.startswith('HitTwoTimes') or fn.startswith('HitThreeTimes') or fn.startswith('HitTwoToFiveTimes') or \
        fn.startswith('HitTenTimes') or fn.startswith('HitOncePerUserTeamMember')
    pick = None
    if tgt in ('AllFoes', 'FoeSide') and m.get('allOpposing'):
        pick = m['allOpposing']
    elif tgt == 'AllNearFoes' and m.get('nonUser'):
        pick = m['nonUser']
    elif multi and m.get('multiHitMove'):
        pick = m['multiHitMove']
    else:
        pick = m.get({'Physical': 'physicalMove', 'Special': 'specialMove', 'Status': 'statusMove'}[cat])
    if pick and pick in defined:
        return 'generic', pick
    if pick:
        return 'generic-broken', pick
    return 'tackle', 'TACKLE'


def sounds():
    """Sound names the animation code plays -> where; split into shipped / stand-in / silent.

    A name is looked up under Audio/SE whatever its letter case, as mkxp-z's path cache does (names whose case
    differs from the file's are listed, since they would be silent in an engine without that cache). Stand-ins come
    from ANIM_SE_STANDINS in 016_Bridge_MoveAnimWiring.rb."""
    files = {}
    dirs = [os.path.join(GAME, 'Plugins', 'Elite Battle DX'), os.path.join(ROOT, 'plugins', 'Prismfall EBDX Bridge')]
    for d in dirs:
        for base, _dirs, names in os.walk(d):
            for n in names:
                if n.endswith('.rb'):
                    files[os.path.join(base, n)] = open(os.path.join(base, n), encoding='utf-8', errors='replace').read()
    used = {}
    for path, text in files.items():
        if 'Move Animations' not in path and 'MoveAnim' not in path and 'Anim' not in os.path.basename(path):
            continue
        for m in re.finditer(r'pbSEPlay\(\s*"([^"#]+)"', text):
            used.setdefault(m.group(1), set()).add(os.path.splitext(os.path.basename(path))[0])
    standins = {}
    for path, text in files.items():
        blk = re.search(r'ANIM_SE_STANDINS\s*=\s*\{(.*?)\}\.freeze', text, re.S)
        if blk:
            standins.update(re.findall(r'"([^"]+)"\s*=>\s*"([^"]+)"', blk.group(1)))

    have = set()
    se = os.path.join(GAME, 'Audio', 'SE')
    for base, _dirs, names in os.walk(se):
        for n in names:
            have.add(os.path.splitext(os.path.relpath(os.path.join(base, n), se))[0].replace(os.sep, '/'))
    have_ci = {h.lower() for h in have}

    def shipped(name):
        # the engine's path cache finds a file whatever its letter case, so a case-only difference still plays
        return name.lower() in have_ci
    out = {'shipped': 0, 'case': [], 'standin': {}, 'silent': {}}
    for name, where in sorted(used.items()):
        if shipped(name):
            out['shipped'] += 1
            if name not in have:
                out['case'].append(name)
        elif name in standins and shipped(standins[name]):
            out['standin'][name] = [standins[name], sorted(where)]
        else:
            out['silent'][name] = sorted(where)
    return out


def main():
    mv = moves()
    defined, alias = animations()
    amap = anim_map()
    rows, counts = [], {}
    for mid, m in mv.items():
        how, anim = resolve(mid, m, defined, alias, amap)
        cat, tgt = m.get('Category', 'Status'), m.get('Target', 'NearOther')
        flags = []
        if how == 'tackle':
            flags.append('TACKLE')
        if how in ('alias-broken', 'generic-broken'):
            flags.append('BROKEN')
        if how in ('generic', 'tackle') and cat == 'Status':
            src = mv.get(anim, {})
            if tgt in SELF_TARGETS and (src.get('Category') != 'Status' or src.get('Target', 'NearOther') not in SELF_TARGETS):
                flags.append('SELF-ATTACK')
            elif how == 'generic':
                flags.append('STATUS-MISFIT')
        counts[how] = counts.get(how, 0) + 1
        rows.append({'id': mid, 'name': m.get('Name', mid), 'type': m.get('Type'), 'category': cat, 'target': tgt,
                     'function': m.get('FunctionCode', ''), 'file': m['_file'], 'how': how, 'animation': anim,
                     'flags': flags})
    orphans = sorted(k for k in defined if k not in mv)
    print('%d moves; %d animations defined (%d for IDs that are no move); %d aliases' % (len(mv), len(defined), len(orphans), len(alias)))
    print('how each move is played:', ', '.join('%s %d' % kv for kv in sorted(counts.items(), key=lambda kv: -kv[1])))
    fl = {}
    for r in rows:
        for f in r['flags']:
            fl[f] = fl.get(f, 0) + 1
    print('flagged:', ', '.join('%s %d' % kv for kv in sorted(fl.items())) or 'none')
    snd = sounds()
    print('sounds asked for by animation code: %d shipped, %d played through a stand-in, %d silent%s' % (
        snd['shipped'], len(snd['standin']), len(snd['silent']),
        (': ' + ', '.join('%s (%s)' % (k, ' '.join(v)) for k, v in snd['silent'].items())) if snd['silent'] else ''))
    if arg('--json'):
        json.dump({'rows': rows, 'orphans': orphans, 'defined': sorted(defined), 'sounds': snd}, open(arg('--json'), 'w'), indent=1)
    if arg('--md'):
        out = ['# Move animations: what the engine plays for each move', '',
               'Generated by `tools/audit_move_anims.py`. Do not edit.', '',
               '%d moves. %s.' % (len(mv), ', '.join('%s: %d' % kv for kv in sorted(counts.items(), key=lambda kv: -kv[1]))), '',
               '- **own**: the move has its own Elite Battle DX animation.',
               '- **alias**: it borrows another move\'s animation (`016_Bridge_MoveAnimWiring.rb`).',
               '- **generic**: no animation of its own; it gets the one `animationmap.txt` names for its type and category.',
               '- **tackle**: nothing matched, so the user tackles the target.', '',
               'Flags: ' + (', '.join('%s %d' % kv for kv in sorted(fl.items())) or 'none') + '.', '']
        for how in ('tackle', 'generic-broken', 'alias-broken', 'generic', 'alias'):
            sel = [r for r in rows if r['how'] == how]
            if not sel:
                continue
            out += ['## %s (%d)' % (how, len(sel)), '', '| Move | Type | Category | Target | Plays | Flags |', '|---|---|---|---|---|---|']
            out += ['| %s | %s | %s | %s | %s | %s |' % (r['name'], r['type'], r['category'], r['target'], r['animation'], ' '.join(r['flags']))
                    for r in sorted(sel, key=lambda r: (r['type'] or '', r['category'], r['name']))]
            out.append('')
        if orphans:
            out += ['## Animations defined for an ID that is no move (%d)' % len(orphans), '', ', '.join(orphans), '']
        out += ['## Sounds', '',
                '%d sound names used by animation code are shipped under that name, %d are missing and play through a '
                'stand-in (`ANIM_SE_STANDINS`), %d are missing with no stand-in and play silent.'
                % (snd['shipped'], len(snd['standin']), len(snd['silent'])), '']
        if snd['case']:
            out += ['Shipped under another letter case (found by the engine\'s path cache): ' +
                    ', '.join('`%s`' % c for c in snd['case']) + '.', '']
        if snd['standin']:
            out += ['| Asked for | Plays | Used by |', '|---|---|---|']
            out += ['| `%s` | `%s` | %s |' % (k, v[0], ', '.join(v[1])) for k, v in snd['standin'].items()]
            out.append('')
        if snd['silent']:
            out += ['Silent: ' + '; '.join('`%s` (%s)' % (k, ', '.join(v)) for k, v in snd['silent'].items()), '']
        open(arg('--md'), 'w', encoding='utf-8').write('\n'.join(out))
    return rows, orphans


if __name__ == '__main__':
    main()
