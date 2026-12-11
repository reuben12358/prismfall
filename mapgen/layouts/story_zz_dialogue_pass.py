"""A dialogue pass over every map (Reuben, 2026-12-11: "also look at dialogues and how those can be improved";
design/DIALOGUE_PASS.md). Runs LAST of the story layers (the name sorts after them), on whatever the layouts and the
other layers wrote, and changes only how a spoken line is shown, never what is said:

  1. A stage direction inside a spoken line comes out. "Juno: (whispering) I'll be loud quietly." showed the
     parenthesis in the text box; the standing rule is that stage directions are never shown (the only narration
     box is `WARNING: <reason>`). The line keeps its speaker, its portrait code and every word that is spoken.
  2. A spoken line too long for two text boxes (over 200 characters) is split at its sentences into lines of at
     most 150, each with the same speaker and portrait code, so nobody talks in a wall of four boxes.
  3. Developer text comes off signs and lines: map numbers ("PYRE KEEP DRAGON ROOSTS (248)") and field ids
     ("(Ossaria, :CRYSTAL_CAVERN)") were printed on in-world signs.
  4. A stage direction in a speaker's name ("Dockworker (from a window): ...") comes out of the name. Object
     labels in capitals (PHOTO, NOTE) keep their description: that is what the player is looking at.

Letters, signs and narration (no "Name: " speaker), and lines with their own line breaks, are left alone.
Re-runnable: a rewritten line no longer matches either rule, so a second run changes nothing. tools/rerun_story_layers.sh
runs it after every other layer.
"""
import glob
import os
import re
import sys

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storylayer as SL

TAG = 'dialogue_pass'
SPEAKER = re.compile(r"^(?P<pf>(?:\\pf\[[^\]]*\])?)(?P<name>[A-Z?\\][\w'\-. &?\\]{0,40}): (?P<text>.*)$", re.S)
PAREN = re.compile(r'^\((?P<dir>[^()]{2,120})\)\s*')
SPLIT_AT = 200
CHUNK = 150


DEV = [(re.compile(r'\s?\((?:Map )?[0-9]{3}\)'), ''),                         # " (248)"
       (re.compile(r'\s?\([0-9]{3}, ?:[A-Z][A-Z_]+\)'), ''),                  # " (764, :CRYSTAL_CAVERN)"
       (re.compile(r"\(([A-Z][\w' ]+), ?:[A-Z][A-Z_]+\)"), r'(\1)'),          # "(Ossaria, :CRYSTAL_CAVERN)"
       (re.compile(r'\s?\(:[A-Z][A-Z_]+\)'), '')]                              # " (:BLEED)"
NAMED = re.compile(r"^(?P<pf>(?:\\pf\[[^\]]*\])?)(?P<name>[A-Z][\w'\-.&]*(?: [A-Z][\w'\-.&]*){0,3}) "
                   r"\((?P<dir>[a-z][^()]{2,40})\): (?P<text>.*)$", re.S)


def dev_clean(line):
    out = line
    for rx, sub in DEV:
        out = rx.sub(sub, out)
    return out


def clean(line, split=True):
    """The line as it should be shown, or None if it is fine as it is."""
    base = dev_clean(line)
    n = NAMED.match(base)
    if n and n.group('name') != n.group('name').upper():
        base = '%s%s: %s' % (n.group('pf'), n.group('name'), n.group('text'))
    if '\n' in base:
        return None if base == line else [base]
    m = SPEAKER.match(base)
    if not m:
        # an unnamed speaker (crowd chatter, a voice off): "(whispering) The footlights..." loses the direction too
        p = PAREN.match(base)
        if p and p.group('dir')[:1].islower() and len(p.group('dir')) <= 40 and base[p.end():]:
            base = base[p.end():]
        return None if base == line else [base]
    pf, name, text = m.group('pf'), m.group('name'), m.group('text')
    out = text
    p = PAREN.match(out)
    if p:
        out = out[p.end():] or '...'
    out = re.sub(r'(\S)  +(\S)', r'\1 \2', out)
    parts = [out]
    if split and len(out) > SPLIT_AT:
        sentences = re.findall(r'[^.!?]+(?:[.!?]+["”\']?|$)\s*', out)
        parts, cur = [], ''
        for s in sentences:
            if cur and len(cur) + len(s) > CHUNK:
                parts.append(cur.strip())
                cur = ''
            cur += s
        if cur.strip():
            parts.append(cur.strip())
        if len(parts) < 2:
            parts = [out]
    new = ['%s%s: %s' % (pf, name, t) for t in parts]
    return None if new == [line] else new


def strings(x, acc):
    if isinstance(x, str):
        acc.add(x)
    elif isinstance(x, list):
        for y in x: strings(y, acc)
    elif isinstance(x, dict):
        for k, v in x.items():
            if k in ('then', 'else', 'branches', 'commands', 'pages'):
                strings(v, acc)
    return acc


TEXT_KEYS = ('text', 'lines', 'intro', 'after', 'message')
SKIP_MAPS = (990,)   # the developer test arena: its labels are meant to show field ids


def fix_text_fields(path, mid):
    """Signs and simple NPCs keep their words in a `text:` (or `lines:`) field, not in page commands."""
    chunks = open(path, encoding='utf-8').read().split('\n---\n')
    for i, chunk in enumerate(chunks):
        doc = yaml.safe_load(chunk)
        if not isinstance(doc, dict) or doc.get('id') != mid:
            continue
        evs, n = doc.get('events') or [], 0
        for e in evs:
            for k in TEXT_KEYS:
                v = e.get(k)
                if isinstance(v, str):
                    new = clean(v, split=False)   # a field that holds one string keeps one string
                    if new:
                        e[k] = new[0]
                        n += 1
                elif isinstance(v, list) and all(isinstance(x, str) for x in v):
                    out = []
                    for x in v:
                        new = clean(x)
                        out.extend(new if new else [x])
                    if out != v:
                        e[k] = out
                        n += 1
        if n:
            lines = chunk.split('\n')
            k = max(j for j, l in enumerate(lines) if l.startswith('events:'))
            chunks[i] = SL._events_chunk(lines, k, evs, i == len(chunks) - 1)
            open(path, 'w', encoding='utf-8').write('\n---\n'.join(chunks))
        return n
    return 0


SKIP_KEYS = ('script', 's', 'cond', 'comment', 'comments', 'condition', 'if', 'graphic', 'move', 'route', 'name', 'story', 'sprite', 'at', 'gfx',
             'trainer', 'rules', 'field', 'bgm', 'se', 'sound', 'item', 'warp', 'to', 'switch', 'var', 'flag')


def rewrite(x):
    """Every shown string, wherever an event keeps it (page commands, ifs, choices, sign text, chatter lists).
    Returns (new value, number of strings changed)."""
    if isinstance(x, list):
        out, n = [], 0
        for y in x:
            if isinstance(y, str):
                new = clean(y)
                if new:
                    out.extend(new)
                    n += 1
                    continue
                out.append(y)
            else:
                v, k = rewrite(y)
                out.append(v)
                n += k
        return out, n
    if isinstance(x, dict):
        out, n = {}, 0
        for k, v in x.items():
            if k in SKIP_KEYS:
                out[k] = v
            elif isinstance(v, str):
                new = clean(v, split=False)
                out[k] = new[0] if new else v
                n += 1 if new else 0
            else:
                out[k], m = rewrite(v)
                n += m
        return out, n
    return x, 0


def main():
    total, maps = 0, 0
    for path in sorted(glob.glob(os.path.join(SL.HERE, 'specs', '*.yaml'))):
        chunks = open(path, encoding='utf-8').read().split('\n---\n')
        changed = False
        for i, chunk in enumerate(chunks):
            try:
                doc = yaml.safe_load(chunk)
            except yaml.YAMLError:
                continue
            if not isinstance(doc, dict) or 'id' not in doc or not doc.get('events') or doc['id'] in SKIP_MAPS:
                continue
            evs, n = rewrite(doc['events'])
            if not n:
                continue
            lines = chunk.split('\n')
            k = max(j for j, l in enumerate(lines) if l.startswith('events:'))
            chunks[i] = SL._events_chunk(lines, k, evs, i == len(chunks) - 1)
            changed = True
            maps += 1
            total += n
            print('map %d: %d line(s)' % (doc['id'], n))
        if changed:
            open(path, 'w', encoding='utf-8').write('\n---\n'.join(chunks))
    print('story_zz_dialogue_pass: %d line(s) on %d map(s) this run' % (total, maps))


if __name__ == '__main__':
    main()
