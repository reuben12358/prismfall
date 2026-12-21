#!/usr/bin/env python3
"""Every act's boss and Warden win rates in one table.

Reads the winrates.json of each batch directory given (tools/harness/run_winrates.rb writes one per run) and prints,
per act, each fight's win rate for the Standard typical team, the Standard prepared team, the Hard prepared team and
the Casual typical team. A batch whose name contains "prep" is the prepared team; the mode comes from the file. When
two batches hold the same fight and column, the newer file wins.

  python3 -I tools/audit/boss_table.py /tmp/claude_em/wr2            # every batch under that directory
  python3 -I tools/audit/boss_table.py DIR --rekey rekey.txt         # adds the cap in force and the foe's ace
                                                                     # (rekey.txt: the PRISM_SHOW_REKEY=1 lines)
"""
import json
import os
import re
import sys

ACTS = [
    ("Act I (Gyms 1-4; caps 25, 30, 35, 40)",
     ["RR1", "RJ0", "RHER", "G1", "RG1", "RT1", "RSALT", "RARI", "RR2", "G2", "RG2", "RMILA", "RKIL", "RCORV",
      "RPOACH", "RCABLE", "G3", "RG3", "RVAULT", "G4", "RG4"]),
    ("Act II (Gyms 5-8; caps 44, 48, 52, 55)",
     ["R5ROM", "G5", "R6JUN", "R6VEX", "G6", "R7DAR", "G7", "R7REID", "G8", "K3", "J2", "WICK", "Q8", "MOURN", "K4"]),
    ("Act III (Gyms 9-12; caps 59, 63, 67, 70)",
     ["R9HOL", "R9ROM", "G9", "R10TES", "G10", "BKYO", "R11SOL", "R11MILA", "G11", "G12", "L3O", "L3M", "L3F", "L3OA",
      "L3FA", "K5", "M12", "KR13"]),
    ("Act IV (Gyms 13-16; caps 74, 78, 82, 85)",
     ["R13ILA", "G13", "M14", "K6", "BGRO", "R14JUN", "G14", "BGIR", "BORI", "R15ROM", "R15HOLROM", "R15HOLMAG", "G15",
      "BZEK", "R16VEX", "R16ROMTES", "R16REIMIL", "G16", "TRIO_KNOW", "TRIO_EMO", "TRIO_WILL", "TRIO_KNOW_R",
      "TRIO_EMO_R", "TRIO_WILL_R", "GUT", "BARR", "KR17", "Q17", "TWARD"]),
    ("Act V (Gyms 17-18, the Festival; caps 88, 90, 95)",
     ["ROWE", "K7", "G17", "R18KAEL", "R18YRSA", "HIRD", "EMBR", "MIXD", "TOLL", "G18", "LAD12", "LAD6", "J4", "K8",
      "K9", "VALEN", "VOSS", "VOSSC", "KING", "QH", "R20TESMIL", "R20REIROM", "R20TAG", "R20ORIN", "R20ORIN_R",
      "E18_TIDE", "E18_ECLIPSE", "E18_DAWN", "ARC", "ARCF", "ARCM", "ARCG", "ARCW", "ARCJ"]),
]


def load(root):
    cells, labels = {}, {}
    files = [os.path.join(root, n, "winrates.json") for n in os.listdir(root)]
    files = sorted((f for f in files if os.path.isfile(f)), key=os.path.getmtime)
    for p in files:   # oldest first: a later run of the same fight and column replaces the earlier one
        prep = "prep" in os.path.basename(os.path.dirname(p))
        fresh = set()
        for r in json.load(open(p)):
            if r["mode"] == "CASUAL":
                col = "CAS"
            elif r["mode"] == "HARD":
                col = "HPREP" if prep else "HARD"
            else:
                col = "PREP" if prep else "STD"
            if (r["fight"], col) not in fresh:
                fresh.add((r["fight"], col))
                cells.pop((r["fight"], col), None)
            c = cells.setdefault((r["fight"], col), {"w": 0, "n": 0, "by": {}, "err": 0})
            c["w"] += r["wins"]
            c["n"] += r["runs"]
            c["err"] += r.get("errors", 0)
            c["by"][r["starter"][0]] = (r["wins"], r["runs"])
            labels[r["fight"]] = r["label"]
    return cells, labels


def cell(c):
    if not c or not c["n"]:
        return "-"
    by = " ".join(f"{k}{c['by'][k][0]}" for k in ("G", "F", "W") if k in c["by"])
    return f"{round(100.0 * c['w'] / c['n'])}% ({by})"


def main():
    args = sys.argv[1:]
    rekey = {}
    if "--rekey" in args:
        i = args.index("--rekey")
        for line in open(args[i + 1]):
            m = re.match(r"REKEY (\S+)\s+badges\s+(\d+)\s+cap\s+(\d+) ->\s+(\d+)\s+foe ace (\S+)", line)
            if m:
                rekey[m.group(1)] = (int(m.group(2)), int(m.group(4)), m.group(5))
        del args[i:i + 2]
    cells, labels = load(args[0])
    seen = set()
    errs = sum(c["err"] for c in cells.values())
    for title, keys in ACTS:
        rows = [k for k in keys if k in labels]
        if not rows:
            continue
        print(f"### {title}\n")
        head = "| Fight | Cap | Foe ace | Standard, typical | Standard, prepared | Hard, prepared | Casual, typical |"
        print(head)
        print("|---|---|---|---|---|---|---|")
        for k in rows:
            seen.add(k)
            b, cap, ace = rekey.get(k, ("", "", ""))
            print(f"| {labels[k]} | {cap} | {ace} | {cell(cells.get((k, 'STD')))} | {cell(cells.get((k, 'PREP')))} | "
                  f"{cell(cells.get((k, 'HPREP')))} | {cell(cells.get((k, 'CAS')))} |")
        print()
    left = sorted(set(labels) - seen)
    if left:
        print("Not placed in an act:", ", ".join(left))
    print(f"Battles that raised an error: {errs}")


if __name__ == "__main__":
    main()
