# REBOOT_PORT — the 12-07 reboot scripts against the built chapters (2026-12-14)

Reuben, 2026-12-14, on B3 ("port the reboot into the built chapters, or restage from the reboot scripts"): "fix it".
Route taken: **the built chapters are the game; the reboot's new scenes are ported into them, and the scripts carry the
game's chapter and gym numbers.** The built Chapters 3–16 hold about 3,700 staged lines; the reboot's versions of
them about 1,330 (`gemini_recommends/CLAUDE_REVIEW_2026-12-09_reboot.md` B2–B3). With Dorian back at Gym 1 and Kaito
at Gym 8 (SPINE Revision 27) the game's order is the built chapters' order again.

## Which script is which chapter

| Script file | Game chapter | Gym (cap) | Layer |
|---|---|---|---|
| `20_SCRIPT_CH0-2.md` | Prologue (the ferry deck), Chapters 1–2 | Dorian, Gym 1 (25) | `story_early.py`, `story_kaito_spar.py` |
| `21_SCRIPT_CH3.md` | Chapter 3 | Tamsin, Gym 2 (30) | `story_early.py` (120–125) and the Ch3 maps |
| `23_SCRIPT_CH4.md` | Chapter 4 | Marisol, Gym 3 (35) | `story_ch4.py` |
| `24_SCRIPT_CH5.md` | Chapter 5 | Rook, Gym 4 (40), before the Gala | `story_ch5.py`, `circuit_gym.py` |
| `25_SCRIPT_CH6.md` | Chapter 6, part 1 (the Darkened Lumen) | — | `story_ch6.py` (608, 180, 612) |
| `26_SCRIPT_CH7.md` | Chapter 6, part 2 (Duneholt) | Sahar, Gym 5 (44) | `story_ch6.py`; Voss's Oasis Tea in `story_ch7.py` (on `CH6_STEP`) |
| `29_SCRIPT_CH8.md` | Chapter 7 (Mirefen) | Corvin, Gym 6 (48) | `story_ch7.py`; the noodle supper in `story_ch8.py` (on `CH7_STEP`) |
| `27_SCRIPT_CH9.md` | Part A: Chapter 8 (Cindervault); Part B: Chapter 9 (Ironreach) | Brann, Gym 7 (52); Kaito, Gym 8 (55) | `story_ch8.py`, `story_ch9.py` |
| `28_SCRIPT_CH10.md` on | the same chapter number | Juno, Gym 9 (59) on | `story_ch10.py` on |

The script files keep their names (the codex, the script-trainer check and the trainer generator read them by name);
each now opens with a note saying where it sits in the game and that its levels are from when it was written.

## The reboot's new scenes

| Scene | Script | Game | Status |
|---|---|---|---|
| Kaito as Gym 1 in the Proving Ring | 20 | Ch1 | **Dropped** with the gym revert: an optional spar (`story_kaito_spar.py`) |
| Larch's send-off, Juno's Bounsweet (J0), Kestrel's six (K1) | 20 | Ch1 | In the game |
| Wenlow & Happiny: the tide-flat Wailmer rescue | 23 | Ch4 | In the game (`story_ch4.py`) |
| "Three in the Morning" (the Lowlight at dawn) | 25 | Ch6 | In the game, shorter (the Act II opener on 608) |
| "Off Camera" & Rook's confession (181) | 25 | Ch6 | **Staged 12-14** on 608 at dawn (talk to Rook after the opener): Tamsin, the toast, the Zap Plate; his gym lines dropped (fought in Ch5) |
| The Voltaic Sluiceworks emergency run (584/585) | 25 | Ch6 | **Not staged**: 584 is off the Reedholms by Ebbmouth (Act I), not under the Lowlight. Its Rotom payoff moved into "Sanitation Order"; Larch's note dropped |
| "Sanitation Order", the tag battle on 608 | 25 | Ch6 | **Staged 12-14** on 608 straight after "Off Camera": Sabine Kroll, PC + Rook ([LEADER_ROOK,Rook,60]) vs Officers Brask and Lomax (Lv 45-46), `:ch6_lowlight_memorial`; Juno's goodbye waits for it |
| Rook's gym | 25 | Ch5 | In the game, in Chapter 5 (not restaged) |
| "Off the Air" (182) | 25 | Ch6 | In the game as the bond quest `CB_ROOK_TAMSIN_2` |
| Voss's Duneholt Oasis Tea | 26 | Ch6 | In the game |
| The four-friend noodle supper & Rotom's Polaroid | 29 | Ch7 | In the game |
| The pre-vote hallway beat (263) | 27 | Ch9 | **Staged 12-14** at the head of "The Vote" (once, `:ch9_hallway`); Rowan's chair is empty, the Teo tail left out (Teo's shafts scene (265, "Somewhere Useful") already plays before the vote in the game) |
| Valen's Verdance dusk walk | 28 | Ch10 | In the game |
| Voss patches into Larch's broadcast (746) | 31 | Ch12 | **Staged 12-14** between the papers and Section Two; Larch's "Aurelian let me talk" on the stair (745) |
| Ilsa vs. Sigrun in the Athenaeum corridor | 32 | Ch13 | In the game |
| Corvin & Rotom's Polaroid at dawn | 35 | Ch16 | In the game |

Not yet checked line by line: the reboot's Pokédex-lore lines and its companion rotation inside scenes that exist in
both versions.

## Checked

Each staged scene plays from its first line to its last in the engine (`tools/harness/visual/flow/010_SceneFlow.rb`,
state set by hand, so a scene check and not a walk): the Ch9 hallway and the vote to CH9_STEP 7 (43 lines, the tag
battle), the Ch12 broadcast to the stair on 745 (42 lines), the Ch6 Lowlight from the opener through Juno's goodbye to
CH6_STEP 1 (64 lines, the tag battle with Rook as partner). The Ch6 walker (`visual/ch6`) now goes through Rook before
Juno; the Ch0-9 chain saves it starts from are not in this workspace, so that walk is still to run.

Still open: the reboot's Pokédex-lore lines and companion rotation inside scenes both versions have.
