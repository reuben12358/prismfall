#!/usr/bin/env python3
# The Seven Hearths, paper test: when the player asks instead of telling, how many of the seven places say yes?
# Each place remembers something you did there. Only histories where Mila comes to the gate count (route_gate.py).
# Run: python3 tools/audit/hearths_asked.py
import collections, itertools, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import route_gate as G

# what the road after the gate adds: Roman beaten clean (Ch15), the White Banner flown (Act IV)
def clean(h, beat): return beat and h["ch8_reids_bridge"] == "turn_in"
def truce(h, banner): return banner and h["ch10_standoff"] != "hollis"

PLACES = collections.OrderedDict([
    ("Frostwick",      lambda h, beat, ban: h["ch10_mila_split"] != "stop_solis" and h["ch10_standoff"] != "hollis"),
    ("the Bride Grove", lambda h, beat, ban: h["ch9_siege"] == "gates" or h["ch1_tide_stone"] == "deal"),
    ("Cogsworth",      lambda h, beat, ban: clean(h, beat) or h["ch4_lumen_split"] == "hold_square"),
    ("Cragholm",       lambda h, beat, ban: ban),
    ("the Glass Dunes", lambda h, beat, ban: truce(h, ban)),
    ("Gravenmoor",     lambda h, beat, ban: True),
    ("Crownhaven",     lambda h, beat, ban: beat and h["ch8_reids_bridge"] != "cover" or h["ch6_mirefen"] == "convoy"),
])

if __name__ == "__main__":
    n = collections.Counter(); each = collections.Counter(); flips = collections.Counter(); seen = collections.Counter(); total = 0
    for h in G.histories():
        if G.at_the_gate(h)[0] != "Mila": continue
        for beat, ban in itertools.product((True, False), repeat=2):
            total += 1
            said = [p for p, f in PLACES.items() if f(h, beat, ban)]
            n[len(said)] += 1
            for p in said: each[p] += 1
    print("histories with Mila:", total)
    print("hearths:", {k: "%d%%" % round(100 * n[k] / total) for k in sorted(n)})
    print("each says yes:", {p: "%d%%" % round(100 * each[p] / total) for p in PLACES})
