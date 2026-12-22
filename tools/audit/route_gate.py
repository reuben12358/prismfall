#!/usr/bin/env python3
# Who is waiting at the gate in Chapter 13? A paper test of design/ROUTES.md, not part of the game.
# Plays every history of the choices up to Chapter 12 and says how often each friend comes, and how much each choice
# matters. Run: python3 tools/audit/route_gate.py
import itertools, collections

KEYS = collections.OrderedDict([
    ("ch1_tide_stone",   ["turned_in", "deal"]),
    ("tessa_ch2",        ["ambush", "ledger"]),
    ("ch4_lumen_split",  ["hold_square", "rush_vault"]),
    ("ch6_mirefen",      ["strike", "convoy", "third_road"]),
    ("ch8_reids_bridge", ["turn_in", "cover", "let_cross"]),
    ("ch9_siege",        ["vault", "gates"]),
    ("ch10_standoff",    ["astrid", "hollis", "mediate"]),
    ("ch10_mila_split",  ["save_frostwick", "stop_solis"]),   # "reid_returns" whenever Reid was covered for
    ("ch10_kyogre*",     ["sea", "under", "stay"]),           # new
    ("ch12_throne*",     ["man", "cells"]),                   # new
])
# (key, value): {friend: pull}. A pull is something they'd say out loud at the gate.
PULL = {
    ("ch1_tide_stone", "deal"):          {"Tessa": 1},
    ("ch1_tide_stone", "turned_in"):     {"Reid": 1},
    ("tessa_ch2", "ledger"):             {"Tessa": 1},
    ("ch4_lumen_split", "hold_square"):  {"Reid": 1},
    ("ch4_lumen_split", "rush_vault"):   {"Mila": 1},
    ("ch6_mirefen", "strike"):           {"Mila": 1},
    ("ch6_mirefen", "convoy"):           {"Tessa": -1, "Reid": 1},
    ("ch6_mirefen", "third_road"):       {"Tessa": 1},
    ("ch8_reids_bridge", "turn_in"):     {"Tessa": 2, "Reid": -2},
    ("ch8_reids_bridge", "cover"):       {"Tessa": -2, "Reid": 2},
    ("ch8_reids_bridge", "let_cross"):   {"Reid": 1},
    ("ch9_siege", "vault"):              {"Reid": 1},
    ("ch9_siege", "gates"):              {"Mila": 1},
    ("ch10_standoff", "astrid"):         {"Mila": 1},
    ("ch10_standoff", "hollis"):         {"Tessa": -1, "Mila": -1},
    ("ch10_standoff", "mediate"):        {"Tessa": 1},
    ("ch10_mila_split", "save_frostwick"): {"Mila": 2},
    ("ch10_mila_split", "stop_solis"):   {"Mila": -1, "Tessa": 1},
    ("ch10_mila_split", "reid_returns"): {"Mila": 2},
    ("ch10_kyogre*", "sea"):             {"Tessa": 1},
    ("ch10_kyogre*", "under"):           {"Reid": 1},
    ("ch10_kyogre*", "stay"):            {"Mila": 1},
    ("ch12_throne*", "man"):             {"Reid": 1},
    ("ch12_throne*", "cells"):           {"Mila": 1, "Tessa": 1},
}
WHO = ["Tessa", "Reid", "Mila"]

def at_the_gate(h):
    s = dict.fromkeys(WHO, 0); last = dict.fromkeys(WHO, -1)
    for i, k in enumerate(KEYS):
        for w, n in PULL.get((k, h[k]), {}).items():
            s[w] += n
            if n > 0: last[w] = i
    top = max(s.values())
    tied = [w for w in WHO if s[w] == top]
    return max(tied, key=lambda w: (last[w], -WHO.index(w))), s   # a tie goes to whoever you helped last

def histories():
    for v in itertools.product(*KEYS.values()):
        h = dict(zip(KEYS, v))
        if h["ch8_reids_bridge"] == "cover":
            if h["ch10_mila_split"] != "save_frostwick": continue
            h["ch10_mila_split"] = "reid_returns"
        yield h

if __name__ == "__main__":
    H = list(histories()); won = collections.Counter(at_the_gate(h)[0] for h in H)
    print("histories", len(H), {w: "%d%%" % round(100 * won[w] / len(H)) for w in WHO})
    def why(h): return sum(1 for k in KEYS if PULL.get((k, h[k]), {}).get(at_the_gate(h)[0], 0) > 0)
    tops = collections.Counter(max(at_the_gate(h)[1].values()) for h in H)
    print("deeds behind the one who comes: fewest %d, most %d" % (min(map(why, H)), max(map(why, H))))
    print("how strong the pull is:", {k: "%.0f%%" % (100 * v / len(H)) for k, v in sorted(tops.items())})
    close = sum(1 for h in H if sorted(at_the_gate(h)[1].values())[-1] - sorted(at_the_gate(h)[1].values())[-2] <= 1)
    print("a close call (one deed from somebody else): %d%%" % round(100 * close / len(H)))
    for k, vs in KEYS.items():
        n = flips = 0; share = {v: collections.Counter() for v in vs + (["reid_returns"] if "mila" in k else [])}
        for h in H:
            share[h[k]][at_the_gate(h)[0]] += 1
            for v in vs:
                if v == h[k]: continue
                g = dict(h, **{k: v})
                if k == "ch8_reids_bridge":
                    if v == "cover": g["ch10_mila_split"] = "reid_returns"
                    elif h[k] == "cover": g["ch10_mila_split"] = "save_frostwick"
                if k == "ch10_mila_split" and h["ch8_reids_bridge"] == "cover": continue
                n += 1; flips += at_the_gate(g)[0] != at_the_gate(h)[0]
        print("%-18s changes who comes in %2d%% of histories | " % (k, round(100 * flips / max(n, 1))) + "; ".join("%s: %s" % (v, " ".join("%s %d%%" % (w[0], round(100 * c[w] / max(1, sum(c.values())))) for w in WHO)) for v, c in share.items()))
