# Dialogue pass (2026-12-11)

Reuben: "also look at dialogues and how those can be improved". Every line the game shows on a map (about 11,600
strings in `mapgen/specs`) was scanned, then a sample was read for voice.

## What is good
The writing is mostly short and in voice: "Marisol: That's the job here. They elected me. They can un-elect me." /
"Renata: He'll say something moving about light in a minute. Everyone will clap, and tomorrow he'll own another
city. Clap anyway. I do." No placeholders, no firearms or bombs, no real-world places, dates or history in what is
shown.

## What was wrong, and what changed
All of it by `mapgen/layouts/story_zz_dialogue_pass.py`, a story layer that runs last (after every other layer, in
`tools/rerun_story_layers.sh`) and changes how a line is shown, never what is said. About 360 lines on 132 maps;
the maps are rebuilt.

| Problem | Example (before) | Now | How many |
|---|---|---|---|
| Stage directions inside spoken lines (the standing rule: stage directions are never shown; the only narration box is `WARNING: <reason>`) | `Juno: (whispering) I'll be loud quietly.` | `Juno: I'll be loud quietly.` | ~100 |
| ...or inside the speaker's name | `Dockworker (from a window): That's... it's not coming back.` | `Dockworker: That's...` | ~20 |
| Walls of text: one spoken line over 200 characters (three or four boxes) | Eirik's 280-character line about Meridian's towers | split at its sentences into lines of at most 95 rendered characters (two lines of the Face Window; it was 150 until 2026-12-27, `tools/audit/line_length.py`), same speaker and portrait | ~20 |
| Developer text on signs: map numbers and field ids | `PYRE KEEP DRAGON ROOSTS — ← West Skybridge to Rampart (245)`, `GEODE HOLLOW 1F (764, :CRYSTAL_CAVERN)` | `... to Rampart`, `GEODE HOLLOW 1F` | ~200 |
| Double spaces | `...Personally?  Excuse me` | one space | ~10 |

Three maps are written by generators at build time (`mapgen/gen_loomhouse.py`, Briarwick's Loomhouse 130-131, and
`mapgen/gen_playhouse.py`, Pell Playhouse 150-154), so the same fixes were made in their source: the audience's
"(whispering)", Juno's two directions, and the Gym Guide's, Weaver Tibb's, Tamsin's and Dorian's long lines split. The
developer test arena (990) keeps its field-id labels on purpose.

Object labels in capitals keep their description (`PHOTO (on the floor, boot-printed): ...`): that is what the
player is looking at, not a stage direction. Letters keep their length.

## Left for Gemini (voice calls, not mechanical) — **ALL COMPLETED (2026-12-13)**
- **Floor codes in speech** (**DONE** — 19 spoken lines fixed across all 8 target maps `645, 665, 684, 685, 704, 744, 884, 891` PLUS bonus spoken floor codes in `680, 746, 760, 764, 784`): rewritten into natural spoken speech ("down here in the sump", "on the floor below", "upstairs", "in the pit", "the upper gallery", "the lower stairwell", "the deep shaft") across `batch6f_miasma_fen_caverns.py`, `batch6e_cinderhorn_volcano.py`, `batch6g_ironreach_quarry_echo.py`, `batch6g_rootdeep_lanternroot.py`, `batch6h_frostfang_snowbriar.py`, `batch6c_zenith_spire.py`, `batch6j_geode_yesterdays.py`, `batch6j_widdershins_kingsmead_barrows.py`, `batch6k_darkglass_stonesleep.py`, `sovereigns_ascent.py`, and `pilgrim_approach.py`.
- **Signpost NPCs that read like a menu** (**DONE**): rewrote `Elowen Wayfarer`, `Road Warden`, and `Elowen Pilgrim` (`batch6g_rootdeep_lanternroot.py`), `Borderland Wayfarer`, `Mirror-Watch Guide`, and `Twilight Wayfarer` — also removing raw `:MINDSCAPE` / `:INVERSE` field tokens from NPC speech (`batch6c_looking_glass.py`), `Lantern Acolyte` & `Moor Wayfarer` (`gravenmoor_town.py`), `Causeway Watch` (`mirefen_town.py`), and `Brink Lookout` (`cogsworth_town.py`) into authentic human habits, worries, and local gossip while keeping every gameplay hint clear.
- **Puzzle examine text repeated word for word** (**DONE**): rotated 4 evocative in-world frozen salt-spray strings across tile index & step-clock frame in `routes_craft.py` (`gust_pages`, Map `568`), and rotated 4 empty-trench, 3 molten-trench, and 3 sub-foundry mould-pit strings across coordinates in `cindervault_gym.py` (`_channel_tile_event` & `_mould_tile_event`, Maps `250–252`).
- **Story weak-spot drafts** (**DONE**): all 8 weak-spot scenes in `design/STORY_WEAK_SPOTS.md` (including Captain Brisk Ch9 canon alignment and Nell's Ch21 epilogue beat) voice-polished in `story/` and ready for Claude's story-layer staging.
- *Map rebuild note (Law 12):* All 17 edited `mapgen/layouts/*.py` files pass `python3 -m py_compile`. See `gemini_recommends/2026-12-13_story-weakspots-voice-and-sakuga-beats/PROPOSAL.md` for the exact rebuild list (so Claude can re-run story layers `story_ch*.py` + `story_zz_dialogue_pass.py` cleanly after regenerating).
