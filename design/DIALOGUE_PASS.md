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
| Walls of text: one spoken line over 200 characters (three or four boxes) | Eirik's 280-character line about Meridian's towers | split at its sentences into lines of at most 150, same speaker and portrait | ~20 |
| Developer text on signs: map numbers and field ids | `PYRE KEEP DRAGON ROOSTS — ← West Skybridge to Rampart (245)`, `GEODE HOLLOW 1F (764, :CRYSTAL_CAVERN)` | `... to Rampart`, `GEODE HOLLOW 1F` | ~200 |
| Double spaces | `...Personally?  Excuse me` | one space | ~10 |

Three maps are written by generators at build time (`mapgen/gen_loomhouse.py`, Briarwick's Loomhouse 130-131, and
`mapgen/gen_playhouse.py`, Pell Playhouse 150-154), so the same fixes were made in their source: the audience's
"(whispering)", Juno's two directions, and the Gym Guide's, Weaver Tibb's, Tamsin's and Dorian's long lines split. The
developer test arena (990) keeps its field-id labels on purpose.

Object labels in capitals keep their description (`PHOTO (on the floor, boot-printed): ...`): that is what the
player is looking at, not a stage direction. Letters keep their length.

## Left for Gemini (voice calls, not mechanical)
- **Floor codes in speech** (14 lines): `Crush Girl Rhona: You made it past the counterweight winches on 1F? Good -
  down here on B1F we don't pull punches!` Signs may say B1F; people say "down here", "upstairs", "the lower
  gallery". Maps 645, 665, 684, 685, 704, 744, 884, 891.
- **Signpost NPCs that read like a menu**: `Elowen Wayfarer: The rainbow mist over Prism Falls is thick across the
  eastern downs right now — rest in Lanternroot before heading toward Verdance!` A hint is better as a person's
  worry or habit ("I always sleep at Lanternroot before the mist. Lost a cart in it once.").
- **Puzzle examine text repeated word for word** (85 frozen salt-spray tiles, 40 casting trenches): fine as
  feedback, but two or three variants per puzzle would make the rooms feel less like a spreadsheet.
- The new scenes written for the story weak spots (`design/STORY_WEAK_SPOTS.md`) are first drafts in the scripts;
  polish them in voice.
