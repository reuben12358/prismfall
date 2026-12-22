#!/usr/bin/env python3
"""Builds the folder the headless suites run in (PRISM_RUN_DIR) from a base project.

    python3 -I tools/harness/make_run_copy.py --base <base project> --dest <new folder>

The base project is one of the two in docs/SETUP.md. Use option A (ChromeValiant's EBDX Renovation, Gen 9 Pack
3.3.8): it is the one the game is played on, so it is the one the suites have to test. Until 2026-12-10 the suites
ran on a copy of option B, whose move and species data differ (docs/SETUP.md, "Which base the tests run on").

What it writes:
  Data/Scripts/NNN_<section>.rb   every section of the base's Data/Scripts.rxdata, in order (boot.rb evaluates them)
  PBS/*.txt                       the base's PBS files, then this repo's under the names tools/package.sh installs
  Plugins/                        the base's Generation 9 Pack and Hotfixes (copied), the Prismfall plugins that
                                  hold battle and story logic (symlinks into this repo, so the tree is what is tested)
  BASE.txt                        which base this is (boot.rb prints it, tools/run_checks.sh puts it in the report)

Not copied: Elite Battle: DX, the mouse and tournament plugins, graphics and audio. The headless engine has no
window; what needs the battle scene is covered by tools/harness/visual/. The first suite run needs PRISM_COMPILE=1.
Scripts.rxdata is read as data (mapgen/rmarshal.py), never executed here.
"""
import argparse
import os
import re
import shutil
import sys
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "mapgen"))
import rmarshal  # noqa: E402

BASE_PLUGINS = ["Generation 9 Pack Scripts", "Generation 9 Pack", "HotFixes", "v21.1 Hotfixes"]
KIT_PLUGINS = ["Prismfall Bosses", "Prismfall Core", "Prismfall Cutscenes", "Prismfall Field Effects",
               "Prismfall Mega", "Prismfall Trials", "Prismfall Z-Power", "Prismfall Puzzles", "Prismfall PMD"]
KIT_PBS = {"trainer_types.txt": "trainer_types_prismfall.txt", "trainers.txt": "trainers_prismfall.txt",
           "items_fields.txt": "items_prismfall.txt", "encounters.txt": "encounters_prismfall.txt",
           "encounters_badgetiers.txt": "encounters_badgetiers.txt", "items_zpower.txt": "items_zpower.txt",
           "items_relics.txt": "items_relics.txt", "ribbons_prismfall.txt": "ribbons_prismfall.txt", "moves_zpower.txt": "moves_zpower.txt", "trainers_trials.txt": "trainers_trials.txt",
           # Velmoran forms (design/VELMORA_FORMS.md)
           "pokemon_forms_velmora.txt": "pokemon_forms_velmora.txt", "moves_velmora.txt": "moves_velmora.txt",
           "abilities_velmora.txt": "abilities_velmora.txt"}


def text(v):
    if isinstance(v, (bytes, bytearray)):
        return bytes(v).decode("utf-8", errors="replace")
    return str(v)


def extract_scripts(rxdata, dest):
    sections = rmarshal.load_file(rxdata)
    os.makedirs(dest, exist_ok=True)
    named = []
    for i, sec in enumerate(sections):
        name, blob = text(sec[1]), sec[2]
        code = zlib.decompress(bytes(blob)).decode("utf-8", errors="replace").replace("\r\n", "\n")
        if not code.strip():
            continue                       # separators and empty sections
        named.append((i, re.sub(r"[^A-Za-z0-9]+", "_", name).strip("_") or "section", code))
    # boot.rb cuts the game loop off the section called Main, and there must be exactly one: the last.
    mains = [k for k, (_, nm, _) in enumerate(named) if nm == "Main"]
    for k in mains[:-1]:
        i, nm, code = named[k]
        named[k] = (i, "___Main___", code)
    for i, nm, code in named:
        with open(os.path.join(dest, "%03d_%s.rb" % (i, nm)), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(code)
    return len(named)


def meta_version(folder):
    path = os.path.join(folder, "meta.txt")
    if not os.path.exists(path):
        return None
    for line in open(path, encoding="utf-8-sig", errors="replace"):
        m = re.match(r"\s*Version\s*=\s*(\S+)", line)
        if m:
            return m.group(1)
    return None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--base", required=True, help="base project folder (holds Data/Scripts.rxdata, PBS/, Plugins/)")
    ap.add_argument("--dest", required=True, help="folder to create; must not exist")
    args = ap.parse_args()
    base, dest = os.path.abspath(args.base), os.path.abspath(args.dest)
    rx = os.path.join(base, "Data", "Scripts.rxdata")
    if not os.path.exists(rx):
        sys.exit("make_run_copy: no Data/Scripts.rxdata in %s" % base)
    if os.path.exists(dest):
        sys.exit("make_run_copy: %s exists; pick a new folder" % dest)
    n = extract_scripts(rx, os.path.join(dest, "Data", "Scripts"))
    os.makedirs(os.path.join(dest, "PBS"))
    npbs = 0
    for f in sorted(os.listdir(os.path.join(base, "PBS"))):
        if f.endswith(".txt"):
            shutil.copy2(os.path.join(base, "PBS", f), os.path.join(dest, "PBS", f))
            npbs += 1
    for src, name in KIT_PBS.items():
        shutil.copy2(os.path.join(ROOT, "pbs", src), os.path.join(dest, "PBS", name))
    os.makedirs(os.path.join(dest, "Plugins"))
    gen9 = None
    for p in BASE_PLUGINS:
        src = os.path.join(base, "Plugins", p)
        if os.path.isdir(src):
            shutil.copytree(src, os.path.join(dest, "Plugins", p))
            if p.startswith("Generation 9"):
                gen9 = meta_version(src)
    for p in KIT_PLUGINS:
        os.symlink(os.path.join(ROOT, "plugins", p), os.path.join(dest, "Plugins", p))
    option = "A" if os.path.exists(os.path.join(base, "PBS", "moves_Gen_9_Pack.txt")) else "B"
    with open(os.path.join(dest, "BASE.txt"), "w", encoding="utf-8") as fh:
        fh.write("option %s, Generation 9 Pack %s, from %s\n" % (option, gen9 or "?", base))
    print("wrote %s: %d script sections, %d base PBS files + %d of ours, option %s (Generation 9 Pack %s)"
          % (dest, n, npbs, len(KIT_PBS), option, gen9 or "?"))
    print("first run: PRISM_RUN_DIR=%s PRISM_COMPILE=1 ruby tools/harness/run_base_sync.rb" % dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
