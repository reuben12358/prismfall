#!/usr/bin/env python3
"""Syntax-check every Ruby script string ('script' commands, 'if' conditions) in mapgen/specs/*.yaml with `ruby -c`.
Usage: check_scripts.py [spec_glob_or_ids...]"""
import glob, os, re, subprocess, sys, tempfile
import yaml

ROOT = '/home/antigravity/pf_wt/mapgen/specs'


def walk(o, path, out):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == 'script' and isinstance(v, str):
                out.append((path + '/script', v, False))
            elif k == 'if' and isinstance(v, str):
                out.append((path + '/if', v, True))
            else:
                walk(v, path + '/' + str(k), out)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            walk(v, path + '[%d]' % i, out)


def norm(s):
    s = re.sub(r'%EV\[([^\]]+)\]%', '1', s)
    return re.sub(r'@@([A-Z][A-Z0-9_]*)', '1', s)


def main():
    import json
    ids = sys.argv[1:]
    files = sorted(glob.glob(os.path.join(ROOT, '*.yaml')))
    if ids:
        files = [f for f in files if os.path.basename(f).split('_')[0] in ids]
    recs = []
    for f in files:
        d = list(yaml.load_all(open(f), Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader)))
        items = []
        walk(d, '', items)
        for path, s, cond in items:
            body = norm(s)
            src = 'def __t\n' + (('if (' + body + ')\nend') if cond else body) + '\nend\n'
            recs.append({'f': os.path.basename(f), 'p': path, 'src': src})
    json.dump(recs, open('/tmp/pf_scripts.json', 'w'))
    rb = r"""
require 'json'
recs = JSON.parse(File.read('/tmp/pf_scripts.json'))
bad = 0
recs.each do |r|
  begin
    RubyVM::InstructionSequence.compile(r['src'])
  rescue SyntaxError => e
    bad += 1
    puts "FAIL #{r['f']} #{r['p']}\n  #{e.message.gsub("\n", "\n  ")}"
  end
end
puts "checked #{recs.size} scripts: #{bad} failures (ISeq compile, def-wrapped)"
"""
    print('specs: %d' % len(files)); sys.stdout.flush()
    subprocess.run(['ruby', '-e', rb])


main()
