# Chapter density standard (adopted 2026-11-22)

Source: `gemini_recommends/2026-11-22_bigjra-chapter-density-benchmark`. It benchmarks Prismfall against the BigJRA 100% guides for Reborn, Rejuvenation and Desolation. Act I (Ch0–4) is the reference slice. Every chapter from Ch5 on is brought up to it.

## Per-chapter floor (every script from Ch14 on is written to this; Ch5–13 get it as retrofit passes)
| Item | Floor |
|---|---|
| Route, gym and dungeon trainers | 12–20 (a PBS block per trainer, with the 3 difficulty versions) |
| Story, boss and rival fights | ≥ 4 |
| EventMons (gift, static, trade, weather/time-gated) | ≥ 3 |
| Optional hangouts and town banter (`pf_hangout`) | 2–4 |
| Glassfall Slivers (100 total) | 4–6 |
| Trial quests wired (no stubs on built maps) | ≥ 3 |
| Badge-tier encounter overlay | one per new badge |
| Optional mini-dungeon | where the benchmark table lists one (Ch7, 12, 13, 16, 19) |
| **Story lines on the main road** (added 2026-12-26) | ≥ 80 |
| **Story scenes** (four lines or more) | ≥ 6 |
| **People who speak in them** | ≥ 6 |

**Why the last three.** The floor had trainers, fights and gifts and nothing for the story, and the late chapters show it: Chapter 1 has 186
lines in 15 scenes, Chapter 14 has 32 in 4. Eighty is where Chapters 6 to 11 sit, so it asks the late game to be as full as the middle, not as
the opening. Counted on the built maps by `tools/audit/story_by_chapter.py` (the table is in `design/CONTENT_BY_CHAPTER.md`); the full run
fails if a chapter loses lines, and `--floor` says what each is short of. The Ruin route's own lines are counted apart and have no floor
yet: on its road a chapter should hold its own against the same 80 once step 4 is written. It is a floor for how much is said, not a
target for how long people talk: 95 characters a line still holds, and a scene played without words is worth more than four lines about it.

**Corrected 2026-12-28.** The counter read "Chapter 18, and not on Ruin" as "on Ruin", so the war on the Glass Dunes was counted as the Ruin route's:
Chapter 18 has 51 lines and ten people, not 26 and three, and Chapter 16 has 68, not 40. The thinnest chapters are **14 (32 lines, three people)** and
19 (39, and the Festival's own words on top), then 18. The same tool now counts the five friends, chapter by chapter: a measure, not a floor. Chapters 3,
7, 12, 13, 14, 15 and 19 have one of the five in them, and on the main road Juno has nothing to say from Chapter 10 to Chapter 15.

The script's own "Density" section lists these, so map and PBS agents can build straight from it.

## Systems adopted
- **Glassfall Slivers:** 100 hidden shards, exchanged at Larch's Lab and Lumen Arcade at 10/25/50/75/100 for stones, seeds, mints, Ability Patch, and an EventMon. They fit the lore: they are shards of the same Glassfall the scar answers to.
- **Velmora Trading Chain**, 6 steps: Ch2 → 5 → 8 → 12 → 16 → 20.
- **Mystery Egg** in Briarwick (Ch3), from 12 curated lines.
- **World Refresh Waves** at Badges 4, 8/9, 13 and 16, plus `encounters_badgetiers.txt` overlays for Badges 5–18.
- **Lumen Grand Arcade floor passes** and the Battle Pavilion (940), shared with CODEX_SPEC.
- **Economy:** as already decided in the Wednesday audit (stone/evo clerk, seeds, EXP Share, Relearner in Saltmere and Lumen).

## Not adopted as written
- "Imprint Relics" (Crest clones): deferred. Megas, Z-moves and fields already carry the buff layer, and a fourth species-specific power system dilutes them. Revisit after Ch21. **Built 2026-12-11** (Reuben: "u can start work on it right now"): eighteen relics, only for species with no Mega, several reading the field: design/IMPRINT_RELICS.md.
- Grade letters stay in the benchmark doc. The floor above is the working target.
