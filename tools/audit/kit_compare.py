#!/usr/bin/env python3
"""The win rates with the game's own kit against the assumed one (Claude, 2026-12-22).

    python3 -I tools/audit/kit_compare.py <game batch dir> <assumed batch dir> [--md]

Each dir is a run_winrates.rb PRISM_OUT (winrates.json): the same fights, modes and seeds, one run with the default
kit (tools/harness/kit.rb: what the game hands out by then) and one with PRISM_KIT=assumed (the lists the harness
used before). Prints each fight's win rate both ways, the change, and the act averages. --md: a Markdown table.
"""
import json
import os
import sys

ACT_OF = {}
ACT_NAMES = ["Act I", "Act II", "Act III", "Act IV", "Act V"]


def acts():
    """The fight order and acts of the difficulty tables (tools/audit/boss_table.py)."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import boss_table  # noqa: E402
    order = []
    for i, (_name, keys) in enumerate(boss_table.ACTS):
        for k in keys:
            ACT_OF[k] = i
            order.append(k)
    return order


def load(d):
    cells, labels = {}, {}
    for r in json.load(open(os.path.join(d, "winrates.json"))):
        c = cells.setdefault(r["fight"], [0, 0, 0])
        c[0] += r["wins"]
        c[1] += r["runs"]
        c[2] += r.get("errors", 0)
        labels[r["fight"]] = r["label"]
    return cells, labels


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    md = "--md" in sys.argv
    game, glab = load(args[0])
    asm, alab = load(args[1])
    order = acts()
    keys = [k for k in order if k in game and k in asm] + sorted(k for k in game if k in asm and k not in order)
    by_act = {}
    rows = []
    for k in keys:
        g, a = game[k], asm[k]
        gp, ap = 100.0 * g[0] / max(g[1], 1), 100.0 * a[0] / max(a[1], 1)
        rows.append((k, glab.get(k, k), gp, ap, g[1], g[2] + a[2]))
        act = ACT_OF.get(k, 4)
        s = by_act.setdefault(act, [0.0, 0.0, 0])
        s[0] += gp
        s[1] += ap
        s[2] += 1
    if md:
        print("| Fight | Game's kit | Assumed kit | Change |")
        print("|---|---|---|---|")
        for k, label, gp, ap, n, err in rows:
            print(f"| {label} | {gp:.0f}% | {ap:.0f}% | {gp - ap:+.0f} |")
    else:
        for k, label, gp, ap, n, err in rows:
            flag = "  ERRORS %d" % err if err else ""
            print(f"{k:12} {label[:58]:58} game {gp:5.1f}%  assumed {ap:5.1f}%  {gp - ap:+6.1f}  (n={n}){flag}")
    print()
    tot = [0.0, 0.0, 0]
    for act in sorted(by_act):
        g, a, n = by_act[act]
        tot[0] += g
        tot[1] += a
        tot[2] += n
        print(f"{ACT_NAMES[act]}: {n} fights, game {g / n:.1f}%, assumed {a / n:.1f}%, change {(g - a) / n:+.1f}")
    if tot[2]:
        print(f"All: {tot[2]} fights, game {tot[0] / tot[2]:.1f}%, assumed {tot[1] / tot[2]:.1f}%, change {(tot[0] - tot[1]) / tot[2]:+.1f}")


if __name__ == "__main__":
    main()
