# Pokémon Prismfall Walkthrough Generator (2026-12-08 Story Reboot RC)

One-command reproducible generator that extracts live game data from the repository and renders [design/WALKTHROUGH.md](../../design/WALKTHROUGH.md) from `template.md`.

## Quick Rebuild

```bash
bash tools/walkthrough/rebuild.sh
```

Environment overrides (optional):
- `PRISMFALL_ROOT` — repo root (auto-detected)
- `PRISMFALL_BASE_PBS` — base Essentials PBS directory (default: `/home/antigravity/pf_engine_run/game/PBS`)
- `WT_TMP` — JSON cache directory (default: `/tmp/wt`)
- `PYTHON` — Python 3 executable with PyYAML installed (default: `/usr/bin/python3`)

## Pipeline Files

- `paths.py` — shared portable path resolution (`PRISMFALL_ROOT`, `PRISMFALL_BASE_PBS`, `WT_TMP`)
- `names.py` — extracts species, forms, moves, abilities, items, trainer types, TM/HM moves, fields, and all 495 compiled map names
- `parse_enc.py` — parses `pbs/encounters.txt` and `pbs/encounters_badgetiers.txt`
- `parse_tr.py` — parses `pbs/trainers.txt` and `pbs/trainers_trials.txt`
- `scan_maps2.py` / `scan_maps.py` — scans all 495 compiled `maps_out/Data/Map*.rxdata` files for visible/hidden item pickups and trainer battles
- `parse_quests.py` — loads the live Ruby Trials plugins (`plugins/Prismfall Trials/`) via Ruby to extract all 156 live hand-crafted quests
- `parse_eventmons.py` — loads live `Prismfall::EventMons` via Ruby to extract all 137 Event Pokémon
- `parse_stones.py` — parses all 65 Mega Stones & Z-Crystals from `design/MEGA_EVOLUTION.md` and `design/Z_MOVES.md`
- `gen.py` — substitutes all `{{...}}` placeholders in `template.md` (`ENC`, `AREAS`, `AREADETAILS`, `TEAM`, `TEAMLINE`, `QUESTS`, `RUINQUESTS`, `POSTGAMEQUESTS`, `EVENTMONS`, `STONES`, `WARDEN_GAUNTLET`, `RUIN_GAUNTLET`, `TRLIST`, `ITEMS`, `TRAINERS`, `FIELD`)
- `verify.py` — automated QA suite verifying zero unresolved placeholders, zero stale/unbuilt/firearm text, exact Story Reboot Gym 1–18 order & level caps, exact `FIELD_MOVE_BADGES`, all 156 quests, all 65 stones/crystals, all 25 Game Overs, all 11 Endings, all 8 Ruin Seeds, and live PBS ace integrity
- `rebuild.sh` — runs the entire extract → render → verify pipeline
