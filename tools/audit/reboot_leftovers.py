#!/usr/bin/env python3
"""Old-story events that are still live on a story-reboot save (S195 on).

A reboot save never advances the old story's step variables (CH7_STEP and the rest stay 0) and never sets its switches,
but it does move V102 STORY_CHAPTER and V101 STORY_ACT. So an old event that is not in 053_StoryReboot.rb's RETIRED
list shows whichever page those values pick. This lists, for each reboot chapter, the old story events ("story: chN"
in the spec) whose live page would

  GATE     turn the player back (a touch page with a backward step) - a wall that can never open,
  AUTORUN  start by itself (autorun / parallel page with commands) - an old cutscene playing in the reboot,
  SETS     write STORY_CHAPTER / STORY_ACT - old chapter numbers written over the reboot's,
  TOUCH    run when stepped on (any other touch page with commands) - an old scene, a transfer or a notice,
  TALK     be an old story character standing there with lines (only with --talk).

  python3 -I tools/audit/reboot_leftovers.py [--chapters 5-13] [--maps 220,240] [--talk]
"""
import glob
import json
import os
import re
import sys

import yaml

STORY_REF = re.compile(r"STORY_CHAPTER|STORY_ACT|CH\d+_STEP|game_variables\[10[12]\]")
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def retired():
    src = open(os.path.join(ROOT, "plugins/Prismfall Core/053_StoryReboot.rb"), encoding="utf-8").read()
    body = src[src.index("RETIRED = {"):]
    body = body[:body.index("\n    }")]
    out = {}
    for m in re.finditer(r"^\s*(\d+)\s*=>\s*\[(.*?)\]", body, re.S | re.M):
        out.setdefault(int(m.group(1)), set()).update(re.findall(r'"((?:[^"\\]|\\.)*)"', m.group(2)))
    # '180 => [...] + (32..37).map { |y| "To the Meridian Mainline #{y}" }'
    for m in re.finditer(r'^\s*(\d+)\s*=>.*?\((\d+)\.\.(\d+)\)\.map \{ \|(\w)\| "([^"#]*)#\{\4\}([^"]*)" \}', body, re.M):
        for i in range(int(m.group(2)), int(m.group(3)) + 1):
            out.setdefault(int(m.group(1)), set()).add(f"{m.group(5)}{i}{m.group(6)}")
    return out


def holds(cond, chapter, act):
    """Is this page condition true on a reboot save at this chapter? Old variables are 0, old switches off."""
    if not cond:
        return True
    ok = True
    for k, v in cond.items():
        if k == "var":
            name, n = v[0], v[1]
            val = chapter if name == "STORY_CHAPTER" else act if name == "STORY_ACT" else 0
            ok = ok and val >= n
        elif k in ("self", "switch", "switch2", "script"):
            ok = False
        else:
            ok = False
    return ok


def flat(cmds):
    for c in cmds or []:
        yield c
        if isinstance(c, dict):
            for key in ("then", "else"):
                if key in c:
                    yield from flat(c[key])
            if "choices" in c:
                for br in c.get("branches", []):
                    yield from flat(br)


def main():
    a = sys.argv[1:]
    lo, hi = 5, 13
    if "--chapters" in a:
        lo, hi = [int(x) for x in a[a.index("--chapters") + 1].split("-")]
    only = None
    if "--maps" in a:
        only = {int(x) for x in a[a.index("--maps") + 1].split(",")}
    talk = "--talk" in a
    ret = retired()
    rows = []
    for path in sorted(glob.glob(os.path.join(ROOT, "mapgen/specs/*.yaml"))):
        for m in yaml.safe_load_all(open(path, encoding="utf-8")):
            if not isinstance(m, dict) or "events" not in m:
                continue
            mid = m.get("id")
            if only and mid not in only:
                continue
            for e in m["events"] or []:
                name = e.get("name", "")
                tag = str(e.get("story", ""))
                if name.startswith("RB ") or tag.startswith("reboot") or name in ret.get(mid, ()):
                    continue
                if not tag:   # the older layers carry no tag: an event that reads the story's variables is one of theirs
                    if not STORY_REF.search(json.dumps(e.get("pages", []))):
                        continue
                    tag = "old"
                kinds = {}
                for ch in range(lo, hi + 1):
                    act = 2 if ch <= 8 else 3 if ch <= 12 else 4
                    live = None
                    for p in e.get("pages", []):
                        if holds(p.get("cond"), ch, act):
                            live = p
                    if not live or not live.get("commands"):
                        continue
                    text = json.dumps(live["commands"])
                    trig = live.get("trigger", "action")
                    k = None
                    if "STORY_CHAPTER" in text and re.search(r'"var": \["STORY_(CHAPTER|ACT)"', text):
                        k = "SETS"
                    elif trig in ("autorun", "parallel"):
                        k = "AUTORUN"
                    elif trig == "touch" and re.search(r"backward|BACKWARD|Backward", text):
                        k = "GATE"
                    elif trig == "touch":
                        k = "TOUCH"
                    elif talk and trig == "action":
                        k = "TALK"
                    if k:
                        kinds.setdefault(k, []).append(ch)
                for k, chs in kinds.items():
                    rows.append((mid, m.get("name", ""), k, name, tag, chs))
    for k in ("SETS", "GATE", "AUTORUN", "TOUCH", "TALK"):
        sel = [r for r in rows if r[2] == k]
        if not sel:
            continue
        print(f"## {k}: {len(sel)}")
        for mid, mname, _, name, tag, chs in sel:
            span = f"{chs[0]}-{chs[-1]}" if len(chs) > 1 else str(chs[0])
            print(f"  {mid} {mname[:28]:28} [{tag:>5}] {name}  (reboot chapters {span})")
    print(f"{len(rows)} old events live on a reboot save in chapters {lo}-{hi}")


if __name__ == "__main__":
    main()
