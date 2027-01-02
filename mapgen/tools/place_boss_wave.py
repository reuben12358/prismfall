#!/usr/bin/env python3
"""Idempotent placement layer for all 46 Boss Wave wild boss encounters (design/BOSS_WAVE.md).

Places one `RB <Boss Name>` one-time event per registered `:WAVE_C*` boss onto its chapter map
using `storylayer.upsert_in_place` so re-runs are 100% idempotent and never disturb existing
story layers, transfers, or event IDs.

Each event:
  - Uses its verified non-articulation, edge-safe walkable focal coordinate.
  - Shows a non-Through animated `Followers/<SPECIES>` charset (`Followers/KRICKETUNE_1` for Velmoran Kricketune).
  - Acts its meeting with you and its leaving (Prismfall::BossStage); there is no box of narration (the WARNING-only law).
  - Starts `Prismfall::Bosses.wild_battle(:ID)`.
  - Gates victory strictly on `$game_variables[1] == 1` (passes `tools/check_wild_gates.py`).
  - Sets `pfm_set(:wave_...)` and flips Self Switch A to hide on Page 2.
  - Stands where its map's drawing has it: the place is read back from the spec.
"""
import glob
import os
import sys

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MAPGEN = os.path.join(ROOT, "mapgen")
SPECS_DIR = os.path.join(MAPGEN, "specs")
sys.path.insert(0, os.path.join(MAPGEN, "layouts"))

import storylayer as SL

# (boss_id, map_id, species, form, title, how it meets you, how it goes): plugins/Prismfall Bosses/139_Boss_Stage.rb
BOSS_WAVE_DATA = [
    ("WAVE_C01_SQUAWKABILLY", 533, "SQUAWKABILLY", 0, "RB Cliff-Crest Squawkabilly", "hop", "fly"),
    ("WAVE_C01_KRICKETUNE", 519, "KRICKETUNE", 1, "RB Velmoran Kricketune", "call", "walk"),
    ("WAVE_C01_FIDOUGH", 532, "FIDOUGH", 0, "RB Hearth-Root Fidough", "hop", "walk"),
    ("WAVE_C01_SKWOVET", 517, "SKWOVET", 0, "RB Hoard-Lord Skwovet", "hop", "walk"),
    ("WAVE_C02_VOLCARONA", 524, "VOLCARONA", 0, "RB Sun-Loom Volcarona", "rear", "fly"),
    ("WAVE_C02_DACHSBUN", 516, "DACHSBUN", 0, "RB Fernhole Dachsbun", "hop", "walk"),
    ("WAVE_C02_GREEDENT", 515, "GREEDENT", 0, "RB Grotto-King Greedent", "stamp", "walk"),
    ("WAVE_C03_FLOATZEL", 564, "FLOATZEL", 0, "RB Riptide Floatzel", "hop", "splash"),
    ("WAVE_C04_EELEKTROSS", 584, "EELEKTROSS", 0, "RB Sluice-Coil Eelektross", "rear", "dig"),
    ("WAVE_C05_SANDACONDA", 616, "SANDACONDA", 0, "RB Brass-Coil Sandaconda", "rear", "dig"),
    ("WAVE_C06_COALOSSAL", 624, "COALOSSAL", 0, "RB Ossuary Coalossal", "stamp", "walk"),
    ("WAVE_C07_TOEDSCRUEL", 639, "TOEDSCRUEL", 0, "RB Sump-Stalker Toedscruel", "hop", "walk"),
    ("WAVE_C08_CENTISKORCH", 674, "CENTISKORCH", 0, "RB Kiln-Back Centiskorch", "rear", "dig"),
    ("WAVE_C09_GOGOAT", 677, "GOGOAT", 0, "RB Briar-Horn Gogoat", "stamp", "walk"),
    ("WAVE_C10_ARBOLIVA", 697, "ARBOLIVA", 0, "RB Heartwood Arboliva", "still", "walk"),
    ("WAVE_C11_LAPRAS", 723, "LAPRAS", 0, "RB Tide-Psalm Lapras", "call", "splash"),
    ("WAVE_C12_FLORGES", 737, "FLORGES", 0, "RB Wire-Bloom Florges", "still", "fade"),
    ("WAVE_C13_TYRANITAR", 765, "TYRANITAR", 0, "RB Geode-Crusher Tyranitar", "stamp", "walk"),
    ("WAVE_C14_KOMMOO", 779, "KOMMOO", 0, "RB Jawbone Kommo-o", "call", "walk"),
    ("WAVE_C14_RHYPERIOR", 776, "RHYPERIOR", 0, "RB Tomb-Breaker Rhyperior", "stamp", "walk"),
    ("WAVE_C15_DUSKNOIR", 823, "DUSKNOIR", 0, "RB Mirror-Warden Dusknoir", "still", "fade"),
    ("WAVE_C15_CHANDELURE", 835, "CHANDELURE", 0, "RB Noonless Chandelure", "call", "fade"),
    ("WAVE_C15_MANDIBUZZ", 843, "MANDIBUZZ", 0, "RB Wraith-Wing Mandibuzz", "hop", "fly"),
    ("WAVE_C15_MAGNEZONE", 817, "MAGNEZONE", 0, "RB Slag-Core Magnezone", "call", "fly"),
    ("WAVE_C15_HIPPOWDON", 829, "HIPPOWDON", 0, "RB Cinder-Maw Hippowdon", "stamp", "dig"),
    ("WAVE_C15_KLINKLANG", 837, "KLINKLANG", 0, "RB Foundry-Gear Klinklang", "call", "fly"),
    ("WAVE_C15_KROOKODILE", 847, "KROOKODILE", 0, "RB Slag-Jaw Krookodile", "rear", "walk"),
    ("WAVE_C15_CROBAT", 804, "CROBAT", 0, "RB Barrow-Shade Crobat", "hop", "fly"),
    ("WAVE_C16_KINGDRA", 822, "KINGDRA", 0, "RB Abyss-Current Kingdra", "rear", "splash"),
    ("WAVE_C16_DHELMISE", 824, "DHELMISE", 0, "RB Spire-Anchor Dhelmise", "stamp", "fade"),
    ("WAVE_C16_SEISMITOAD", 825, "SEISMITOAD", 0, "RB Air-Hall Seismitoad", "stamp", "splash"),
    ("WAVE_C16_METAGROSS", 826, "METAGROSS", 0, "RB Gilded-Vault Metagross", "stamp", "walk"),
    ("WAVE_C16_DURALUDON", 828, "DURALUDON", 0, "RB Ironbloom Duraludon", "still", "walk"),
    ("WAVE_C17_TOGEKISS", 854, "TOGEKISS", 0, "RB Gloam-Plume Togekiss", "call", "fly"),
    ("WAVE_C17_GARDEVOIR", 858, "GARDEVOIR", 0, "RB Verge-Seer Gardevoir", "still", "fade"),
    ("WAVE_C17_HATTERENE", 866, "HATTERENE", 0, "RB Silence-Witch Hatterene", "rear", "fade"),
    ("WAVE_C17_HYDREIGON", 844, "HYDREIGON", 0, "RB Lightless Hydreigon", "stamp", "fly"),
    ("WAVE_C17_OBSTAGOON", 853, "OBSTAGOON", 0, "RB Blindwater Obstagoon", "rear", "walk"),
    ("WAVE_C18_GARCHOMP", 864, "GARCHOMP", 0, "RB Wyrmscar Garchomp", "stamp", "walk"),
    ("WAVE_C18_SALAMENCE", 869, "SALAMENCE", 0, "RB Ash-Hollow Salamence", "stamp", "fly"),
    ("WAVE_C19_NOIVERN", 884, "NOIVERN", 0, "RB Ascent-Echo Noivern", "call", "fly"),
    ("WAVE_C19_DRAGONITE", 885, "DRAGONITE", 0, "RB Sovereign-Guard Dragonite", "hop", "fly"),
    ("WAVE_C19_AERODACTYL", 886, "AERODACTYL", 0, "RB Summit-Fang Aerodactyl", "rear", "fly"),
    ("WAVE_C19_MILOTIC", 888, "MILOTIC", 0, "RB Glassfall Milotic", "still", "splash"),
    ("WAVE_C20_MAMOSWINE", 880, "MAMOSWINE", 0, "RB Pilgrim-Tusk Mamoswine", "stamp", "walk"),
    ("WAVE_C20_AGGRON", 892, "AGGRON", 0, "RB Toll-Bastion Aggron", "stamp", "walk"),
]


def main():
    changed_maps = []
    for bid, mid, sp, form, title, meet, leave in BOSS_WAVE_DATA:
        spec_path = glob.glob(os.path.join(SPECS_DIR, f"{mid}_*.yaml"))[0]
        now = [e for d in yaml.load_all(open(spec_path, encoding="utf-8"), Loader=yaml.CSafeLoader) if d and d["id"] == mid
               for e in d.get("events") or [] if e.get("name") == title]
        if len(now) != 1: raise SystemExit(f"{title} stands on map {mid} {len(now)} times")
        x, y = now[0]["at"]; facing = now[0]["pages"][0].get("graphic", {}).get("dir", "down")
        sprite = f"Followers/{sp}_{form}" if form else f"Followers/{sp}"
        flag = bid.lower()

        cmds = [
            {"script": f"Prismfall::BossStage.meet(get_self, :{sp}, {form}, :{meet})"},
            {"script": f"Prismfall::Bosses.wild_battle(:{bid})"},
            {
                "if": "$game_variables[1] == 1",
                "then": [
                    {"script": f"Prismfall::BossStage.leave(get_self, :{leave})"},
                    {"script": f"pfm_set(:{flag})"},
                    {"selfswitch": ["A", True]},
                ],
            },
        ]

        ev = {
            "type": "event",
            "name": title,
            "at": [x, y],
            "pages": [
                {
                    "graphic": {"sprite": sprite, "dir": facing},
                    "trigger": "action",
                    "step": True,
                    "move": "fixed",
                    "commands": cmds,
                },
                {
                    "cond": {"self": "A"},
                    "trigger": "action",
                    "through": True,
                    "commands": [],
                },
            ],
        }

        if SL.upsert_in_place(spec_path, mid, [ev]):
            changed_maps.append(mid)
            print(f"  Placed {bid:24s} -> map {mid:3d} ({os.path.basename(spec_path)}) at ({x},{y}) [{sprite}]")
        else:
            print(f"  Unchanged {bid:21s} -> map {mid:3d}")

    print(f"\nPlaced/updated {len(BOSS_WAVE_DATA)} bosses ({len(changed_maps)} specs modified).")


if __name__ == "__main__":
    main()
