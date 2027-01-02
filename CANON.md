# Which Prismfall is the real one (Claude, 2026-12-26)

An outside reviewer found three generations of story in this repository, each claiming authority. This page settles
which is which. Every other document either agrees with it or carries a banner pointing here.

**What v8 is, on one page (routes, gates, endings and their names, post-game, fields, what is built): `design/V8_SPEC.md`.** It's the only one (Gemini, REVIEW 92). Quote it, and
don't write another. `tools/audit/v8_spec.py` holds it to the code and to the compiled maps; `--check` fails if Gemini's two documents don't match it either (`--theirs` lists where).

## 1. Ground truth: what is built

The game is what `pbs/`, `plugins/`, `mapgen/layouts/` and `maps_out/` say. When a document and those disagree, the
document is stale. Numbers (levels, teams, win rates) come from `pbs/trainers.txt` and the harness, not from prose.

## 2. The built story: the reboot (December 2026)

Twenty chapters. Orin Vey, Champion Harlan, the four friends (Tessa, Reid, Mila, Roman), Ilana and Vex as Orin's
fixers, Dr. Solis. Twelve weighed choices, Vex's five offers, the Festival web, four endings.

| What | Where |
|---|---|
| Scenes on the maps | `mapgen/layouts/story_reboot_ch1.py` to `ch20.py`, and the `story_zzz_*` layers over them |
| Scripts they were built from | `story/50_REBOOT_SCRIPT_CH1.md` to `story/70_REBOOT_SCRIPT_RUIN_FINALE.md` |
| Who you become, the tallies, the tipping point | `design/WHO_YOU_BECOME.md`; Core 085, 052, 079 |
| Endings as built (who you became picks one; no menu since 2026-12-27) | `design/ENDINGS.md`; Core 059, 085, 099; `story_reboot_ch20.py` |
| The Ruin route as built | `design/RUIN_ROUTE.md`; Bosses 134, 137 |
| The Festival | `design/FESTIVAL_WEB.md`; Core 082 to 084 |
| The Eighteen | `design/THE_EIGHTEEN.md`; Bosses 122 |
| The post-game | `design/GLASS_HORIZON.md` |

## 3. The story that ships: the four routes (v8, *The Living Jewel*). Decided; Route I is being built over section 2

**Reuben, 2026-12-27: "the one i recently worked with gemini on, thats the story that ships".**

`gemini_recommends/2026-12-26_v7-multi-ending-and-ruin-architecture/PROPOSAL.md` (Gemini, v8) and its
`SHOWCASE_SCRIPTBOOK.md`; `docs/STORY_REVIEW_PACKET_V8.md` describes it. This is the target. Section 2 is what a
player gets today, with the parts of v8's Route I that are in it by now (`design/V8_SPEC.md`, section 5). The Accord Oversight route and the Ilana and
Antumbra route are in no map or plugin yet.

**How it is built.** Reuben left the open rulings to Gemini ("ill leave the decisions up to you", 2026-12-27) and told Claude to
get to work: `gemini_recommends/REVIEW.md` 71 has all of them. One shared road; each route owns three chapters (II: 5, 15, 20;
III: 9, 14, 20; IV: 12, 16, 20). Route I to finished quality first, then Ruin, then II, then III. 4B has no post-game; 1D and 1E
are variations inside Route I's ending. Where the documents differ, `design/V8_SPEC.md` wins (REVIEW 92). `REVIEW.md`, `ANSWERS_66_2.md` and the proposal are how it was arrived at.

## 4. Superseded proposals (kept for their reasoning; do not build from them)

`design/ROUTES_FOUR.md`, `design/ROUTES.md`, `design/ENDINGS_WRITTEN.md`, `design/ENDINGS_PITCH.md`,
`design/RUIN_OUTLINE.md`, `scratch/endings/`. All replaced by section 3. The Reckoning, the Hearths and the Watch are
names from these drafts and from nothing that is built or proposed now.

## 5. The story before the reboot (superseded)

Twenty-one chapters; Voss, Valen, Kestrel, Morwen, Hesper, the Octave. Those names are permanently removed
(`gemini_brain/references/decisions_log.md`, 2026-12-20). The game's own check (`run_new_story_text`) finds no line
of it on any map a new save reaches.

- `story/03_CAST.md` to `story/16_SIDEQUESTS_AND_BONDS.md`, `story/20_SCRIPT_CH0-2.md` to `story/46_*`:
  the old story. `story/15_COMEDY.md` describes a comedy system the reboot does not have.
- `story/00_OVERVIEW.md`, `01_WORLD_LORE.md`, `02_FACTIONS.md`: the **world** in them (kingdoms, the Veiled Synod,
  geography) is still in use; the **cast and plot** in them are the old story. Gemini owns these and their banners.
- `design/CHAPTER_BEATS.md`, `STORY_WEAK_SPOTS.md`, `NARRATIVE_KEYS.md`: the old story.
- `design/SPINE.md`: its **numbered revisions are rules and still bind** (level caps, Mega and Z, Shedinja, Cap Lock:
  the newest revision wins). Its story spine, cast, Festival path and chapter list below the revisions are the old
  story.
- 59 Trials quests written for the old story cannot be reached on a new save; `design/TRIALS_QUESTS.md` is generated
  and still lists them.

## 6. Stale numbers

`design/BALANCE.md`, `design/TRAINER_FIELD_PLAYBOOK.md`, the Casual levels in `design/THE_EIGHTEEN.md`,
`design/DIFFICULTY_ALL_ACTS.md` and `design/KIT_WINRATES.md` where they name the old cast. Measure again before
designing from them: `tools/harness/run_winrates.rb`.
