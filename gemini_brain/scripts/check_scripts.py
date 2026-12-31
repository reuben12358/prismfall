#!/usr/bin/env python3
"""Compile-check every Ruby script string ('script' commands, 'if' conditions)
in mapgen/specs/*.yaml using RubyVM::InstructionSequence.compile (catches
compile-stage errors like 'Invalid next' that `ruby -c` misses).

Usage:
  check_scripts.py [--specs-dir PATH] [spec_ids...]
"""

from __future__ import annotations

import argparse
import glob
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

DEFAULT_ROOT = Path(__file__).resolve().parents[2] / "mapgen" / "specs"


def walk(o, path, out):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == "script" and isinstance(v, str):
                out.append((path + "/script", v, False))
            elif k == "if" and isinstance(v, str):
                out.append((path + "/if", v, True))
            else:
                walk(v, path + "/" + str(k), out)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            walk(v, f"{path}[{i}]", out)


def norm(s: str) -> str:
    s = re.sub(r"%EV\[([^\]]+)\]%", "1", s)
    return re.sub(r"@@([A-Z][A-Z0-9_]*)", "1", s)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--specs-dir",
        type=Path,
        default=Path(os.environ.get("PRISMFALL_SPECS_DIR", str(DEFAULT_ROOT))),
        help="Path to mapgen/specs directory (defaults to repo's mapgen/specs)",
    )
    parser.add_argument("ids", nargs="*", help="Optional map ID prefixes to check")
    args = parser.parse_args()

    files = sorted(glob.glob(str(args.specs_dir / "*.yaml")))
    if args.ids:
        id_set = set(args.ids)
        files = [f for f in files if os.path.basename(f).split("_")[0] in id_set]

    recs = []
    for f in files:
        with open(f, encoding="utf-8") as fh:
            docs = list(yaml.load_all(fh, Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader)))
        items = []
        walk(docs, "", items)
        for path, s, cond in items:
            body = norm(s)
            src = "def __t\n" + (("if (" + body + ")\nend") if cond else body) + "\nend\n"
            recs.append({"f": os.path.basename(f), "p": path, "src": src})

    rb = r"""
require 'json'
recs = JSON.parse(File.read(ARGV[0]))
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
exit(bad > 0 ? 1 : 0)
"""
    print(f"specs: {len(files)}", flush=True)
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as tmp:
        json.dump(recs, tmp)
        tmp_path = tmp.name
    try:
        proc = subprocess.run(["ruby", "-e", rb, tmp_path], check=False)
        return proc.returncode
    finally:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass


if __name__ == "__main__":
    sys.exit(main())
