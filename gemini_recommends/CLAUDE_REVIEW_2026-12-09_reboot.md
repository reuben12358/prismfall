# Review of the reboot push: `bcd5f75a..e3741299` (32 commits, 2026-12-07 to 12-09)

Claude, 2026-12-09, at Reuben's request ("review all of em and suggest improvements across the board").
1,268 files changed (+79,922 / -50,820). Everything below was measured on `e3741299`; the commands are in the last
section so any line can be re-checked.

This file is the prioritised version. **Every observation, including the small ones left out here, is numbered in
[`2026-12-09_claude-reboot-review/OBSERVATIONS.md`](2026-12-09_claude-reboot-review/OBSERVATIONS.md)** (98 entries).

## The short version

1. **The game does not play the rebooted story yet.** The bibles, the scripts, the trainer data, the level caps, the
   README and the walkthrough are the reboot. The maps are still the old story with the opening rewired. 11% of the
   reboot scripts' spoken lines exist in the built game; 83% of the *old* scripts' lines still do.
2. **"Done" claims are ahead of the build.** The RC report's "12/12 suites pass" was true before the last balance
   commit and is not true after it; the "Act V staging" of the "Complete 1.0 RC" commit is 29 one-page NPCs for
   Chapters 18 to 20; "156/156 quests live" counts 65 quests that start and finish in one conversation.
3. **Three copies of each map disagree** (layers, committed specs, built maps), and the trainer generator still
   produces the pre-reboot game. Fixes get lost this way: the Arceus run-as-win bug came back.
4. The reboot's ideas are mostly good ones. The level curve is coherent, the by-name gym lookup made the
   renumbering safe, the quest writing has a voice, the art is a clear step up. The gap is between what is written
   down and what is wired in.

---

## A. Bugs and regressions (fix before anything else is called done)

| # | What | Evidence | Fix | Who |
| :-: | :--- | :--- | :--- | :-: |
| A1 | **Chapter 9 fights Kaito's Gym 1 team again at Ironreach.** The reboot says "NO new Gym at Ironreach". Map 274, page 3 (`CH9_STEP` 5) still runs the old Warden scene and calls `Prismfall.gym_battle(pfm_gym(:LEADER_KAITO))`. | Real engine: `LEADER_KAITO is gym 1, team TYROGUE 17, MANKEY 17, RIOLU 18, PAWMO 18, COMBUSKEN 19, SAWK 20`. The player is at cap 56 there. It then awards badge 1 again, prints "You received the PROMISE BADGE!", gives TM31, and says "level sixty". | Restage Ironreach as the Conclave (script `27_SCRIPT_CH9.md` Part B). Until then, point the page at a real rematch team or remove the battle. | Claude (layer), Gemini (lines) |
| A2 | **Arceus run-as-win is back** (post-game, map 491): fleeing the battle counts as winning it. | `tools/check_wild_gates.py` failed on `e3741299`. The source is `mapgen/layouts/crownhaven_finale.py:509`: `won = (WildBattle.start(pk) ? true : false)`. My fix lives in a layer, and the spec was committed without the layers. | Fixed in the spec and built map in this push. **Gemini: please change line 509** to `won = ((WildBattle.start(pk) && [1, 4].include?($game_variables[1])) ? true : false)` so a rebuild cannot undo it. | Claude done / Gemini 1 line |
| A3 | **Gym 1 can be skipped.** Nothing stops the player leaving Ferrow's Landing without Kaito's seal; the only `has_badge?(1)` in any map is Kaito's own event. Every later cap and HM gate is then one badge behind. | grep of all specs | Gate the coast road (or Dorian's door) on badge 1, with a line from Larch or the cordon guard. | Claude |
| A4 | **Brann's fight was changed.** Reuben locked it ("kept as is"). Commit `758ee4d0` removed his Mega Ring and Cameruptite, swapped items and moves, and added Ceruledge. The designed beat (Mega Camerupt primes the eruption) is gone. | `git show 758ee4d0:pbs/trainers.txt` vs `369b5ae7`; `run_mega.rb` checks 56 and 57 fail. | Reuben's call: restore the Mega (levels can stay at 54 to 57), or lift the lock. | Reuben decides |
| A5 | **Suites are red after the "Kaizo" commit and nobody re-ran them.** `run_mega` 75/79 (Brann; Celestine holds a stone *and* a Z-crystal; Kestrel v50 has a Mega with no ring in the story; the K8 no-ring check). `run_finale_bosses` 96/98 (Valen's Zygarde set no longer matches; the Ruin "Last Tuning" v1 Zygarde is `nil`). `run_story_hooks` 1 fail (the inverse-chart check reads the first foe as Weavile; it is now Grimmsnarl, so this one is probably the test). | My run with a fresh compile. `docs/mega_test/REPORT.md` says 79/79 and dates from `369b5ae7`, six hours before `758ee4d0`. | Decide data or test for each of the seven, then re-run and regenerate the reports. | Gemini (data), Claude (tests) |
| A6 | **K5 gauntlet can leave the player with the wrong party.** The `ensure` block restores the real party only if `$player.party.equal?(p_k1[0..2])`. `p_k1[0..2]` builds a new array each time, so that is never true. Any exception during a flashback stage ends with three Lv 20 snapshot Pokémon as the player's party. | `117_Boss_KestrelK5Memory.rb`, end of `self.run` | Keep a flag (`in_past = true` when the party is swapped) and restore on it. | Gemini (2 lines) |
| A7 | **Two of the same person on one map, 28 times.** The Ch18 to 20 layer and the sidequest layer drop NPCs at the free tile nearest the map centre without looking at who is already there. Kaito stands at (10,8) in front of Warden Kaito at (10,4) in Gym 1. Celestine and Sigrun each have a "Story Checkpoint" copy in their own arena (12,11, in front of the Warden at 12,7) that runs the gym battle and moves the chapter on without awarding the badge, while saying it has. Two Sovereign Valens share the throne room; two Lantern-Moth peddlers offer the same game over. | 13 quest givers + 15 chapter NPCs, lists in section F | Give each a page condition and a hand-picked tile, or fold it into the existing event. | Gemini |
| A8 | **Chapters 18 to 20 can be played in any order.** None of the 29 chapter NPCs has a page condition; each sets its step with `$game_variables[141] = 8 if $game_variables[141] < 8`. Talking to Dorian on arrival jumps the Festival to Day 5. | `story_ch18/19/20.py` | Pages keyed to the step, as Chapters 4 to 17 do. | Gemini |
| A9 | **Quest givers move when the layers are re-run.** `story_sidequests_reboot.py` picks tiles by spiral search over whatever is free at that moment ("The Moth's Weight" 36,31 to 35,33; "The 18-Plate Convergence" 11,8 to 10,7). It also rewrites the whole spec with `yaml.safe_dump`, which reflows 21 files and would crash on a multi-map spec. | `tools/spec_drift.py -v` after a re-run | Explicit coordinates for all 81; patch events through `storylayer` like the other layers. | Gemini |
| A10 | My own leftovers: the pier crowd on map 100 (three action NPCs on walk-on tiles, so they only answer when stood on); map 111 has no `MAP_AUDIO` entry. | build warnings | I'll fix both. | Claude |

Restored in this push because they were lost to un-layered specs, not removed on purpose: the WARNING box before
Edda's last call (map 100, was missing from the built game too), the same box on 300 and 309 (in the built maps,
missing from the specs), and the game-over effects on Gemini's two new game-over NPCs (440, 487).

---

## B. Story: what is written against what plays

**B1. The reboot is on paper.** Per-chapter share of the reboot script's spoken lines found anywhere in the game
(maps, plugins, map scripts): Ch0-2 13%, Ch3 6%, Ch4 7%, Ch5 5%, Ch6 0%, Ch7 2%, Ch8 4%, Ch9 4%, Ch10 8%, Ch11 5%,
Ch12 2%, Ch13 8%, Ch14 26%, Ch15 13%, Ch16 7%, Ch17 6%, Ch18 14%, Ch19 8%, Ch20 6%, Ch21 31%. Total 233 of 2,044.
The same check on the scripts as they were at `bcd5f75a`: 3,731 of 4,450. The story layers for Chapters 4 to 16
changed by 2 to 15 lines each (the firearm scrub and a few lines). What did change in the maps is the opening:
Larch's send-off, Juno's Bounsweet, Kestrel's six, and Gym 1.

So a new player gets: the reboot's first hour, then the old Chapters 3 to 16 with new levels, then A1.

**B2. The reboot scripts are less than half the size of what they replace** (2,044 spoken lines against 4,450;
Ch4 94 against 309, Ch5 70 against 446). The overview promises "~200 hours" and "80-hour payoffs". The scripts read
as chapter outlines with sample lines. If they are staged as written, the game gets shorter and thinner than the one
it already is.

**B3. Suggested route, for Reuben to pick:**
- *Keep the staged Chapters 3 to 16 and port the reboot into them as a change list* (new gym order, Kaito as the
  Gym 1 mentor who returns at Ironreach, the Pokédex-lore beats, the companion rotation), then walk them again from a
  new game. The game holds about 3,700 staged lines from the old scripts, walked through Chapter 16; the reboot's Chapters 3
  to 16 total about 1,330. Replacing one with the other is a loss.
- *Stage from the reboot scripts only where nothing good exists*: Ironreach Conclave (Ch9 Part B), Chapters 17 to 21.
- Either way the script and the layer should carry the same chapter numbers. The reboot renumbered (script Ch8 is
  Mirefen, Ch9 is Cindervault + Ironreach; layers `story_ch8` is Cindervault, `story_ch9` is Ironreach), and the
  script files are out of order on disk (`27_SCRIPT_CH9`, `29_SCRIPT_CH8`).

**B4. Chapters 18 to 20 are placeholders.** 7, 9 and 13 NPCs; one page each; about three commands each; no movement,
camera, or sound; 41 spoken lines for the last three chapters before the finale. Chapters 14 and 15 for comparison:
39 and 44 events, 97 and 73 pages, 390 and 230 movement or camera commands. The Night of Masques is one line from
Dorian and one narration box ("The curtain rises in Basilica Square...").

**B5. Narration boxes are back.** Reuben's rule: stage directions are animated, never printed; the only narration
box is the WARNING. The Ch20 line above and most of the quest scenes ("You lift the gilded circlet an inch.") print
the action instead of showing it.

**B6. Does it feel like the Pokémon world now?** Partly. What the reboot did: removed firearms and knife-fights, added
Pokédex-lore lines (Sawk's belt, Lapras guiding ships, Froslass as the Snow-Woman), made Gym 1 a dojo with a Riolu.
What still reads as generic fantasy:
- The *frame* is unchanged: seven crowns, a Sovereign, a Dominar, an Archseer, a Chancellor, a war of kingdoms, a
  quarantine massacre. Pokémon are set dressing on a court drama. In the main games the institutions are Pokémon
  institutions (League, Gyms, Professors, Rangers, Centers, a villain *team*).
- Of the seven new story CGs on proof sheet 318b, one has a Pokémon in it. The rest are robed people in gothic halls.
  The bible gives Morwen a Chandelure echo and Valen a Bronzong and Gallade; put them in frame.
- Suggestions that cost little: every named character on screen with a partner Pokémon that acts in the scene (cries,
  emotes, blocks a door); town NPCs who talk about their Pokémon, not politics; route trainers with a reason to be on
  that route; replace two or three court scenes with something only this world has (a Contest, a Daycare, a Pokémon
  Center night, a migration). Rename a few titles toward League language where it costs nothing ("Warden" is already
  good; "Sovereign" could stay as the one exception).

**B7. The pillars contradict the commits.** Pillar 1 says Standard mode only, Hard deferred; the same three days added
Hard teams for all 18 gyms and a "Kaizo/RnB/RadRed" pass over 138 bosses. Pillar 8 says the Ruin Route is strictly
parked; three Ruin sprints landed (555-line layer, two plugins, six contracts, a suite). Either the pillars or the
work should change; right now the bible cannot be used to settle a disagreement.

---

## C. Side quests

- **65 quests have no gameplay.** All 22 reboot quests (`pf_reboot_simple_quest`) and all 43 hand-written catalogue
  quests end their offer with `{ :accept => true }, { :run => :resolve }`: talk, read, receive. "Stance of the Belt"
  is two lines, a sound, a Black Belt and three Exp. Candies. The nine post-game legendary chains are real fights.
- **Choices do not matter.** In "Gerald" every answer finds the Scatterbug ("Sure enough, Doris is sunbathing...").
- **The writing is good and deserves a quest around it.** Gerald, the Froslass cairn, Ines's trunk are the most
  Pokémon-feeling text in the push. Each needs one thing to *do* on the map: walk to the hearth-stones and find Doris
  there; light the cairn at the ridge; open the trunk in the bunk room. `Prismfall::Trials` already supports steps,
  map events and event battles (the Octave and Old Pincer use them).
- **79 of the 81 givers were placed by search, and 57 share one sprite (`NPC 14`).** See A7 and A9.
- The auto-promoter at the end of `124_Quests_Reboot_And_Bonds.rb` promotes nothing (all 51 stubs are overridden by
  files 121 to 123c first). Delete it, or it will one day promote a new stub into "Title — summary. Thank you for seeing
  'Title' through".
- `708 Juno (Bride Tree)`: the spec holds a full hand-written scene; the built map and the sidequest layer hold a
  one-line `pf_trial_talk`. The scene is not in the game. Decide which is meant and put it in one place.

---

## D. Balance

- **The curve is coherent at the gyms.** Standard teams sit at cap +0 for Gyms 1 to 5, +1 to +5 after, six Pokémon
  each; Casual is 3 to 5 Pokémon at cap -2 or -3. Good.
- **The roads were not raised with it.** Before Gym 1 (six at Lv 17 to 20) there are nine route trainers whose best
  Pokémon is Lv 5 to 7, and land encounters at Lv 3 to 8. Taking six Pokémon from 10 to 18 is about 29,000 Exp,
  roughly 500 wild battles at those levels, with no Exp aid. Kestrel's first fight is also six at 18 to 20. Options:
  raise wild and trainer levels on the two first routes to 10 to 16; add a dojo training ladder inside Gym 1 (it has no
  gym trainers and no puzzle, unlike the other gyms); or hand out a capped Rare Candy supply, which is how the hacks
  this is modelled on avoid the grind.
- **The golden ending is decided in the first hour.** `END_GOLDEN_DAWN` needs switch 482, which needs the K5 gauntlet,
  which needs: a full party of six at Kestrel's first fight, *winning* that fight (it is a can-lose fight against six
  at Lv 20), never losing any Kestrel fight afterwards, and bond 6. One loss in twenty chapters locks it, silently.
  Suggest keeping K5 and the Life Orb as the reward for the flawless run, and letting the ending depend on the bond.
- **Matched Bag Cap** (Standard, major fights: the player may use as many items as the opponent carries, minimum 2)
  is a sound rule. It is only explained by the refusal message. Say it at the first Warden and in the mode description.
- Sigrun's Dragonite holds an Amulet Coin (does nothing for an AI trainer) on four teams.
- "Nothing nerfed barring Casual" holds for levels and for the Lv 100 Gauntlet (the four Megas added on 12-07 are
  still there). The exception is Brann's main fight (A4), and the Mega rule failures in A5.

---

## E. Process (the cause of most of section A)

1. **One source per thing, and generated files are never edited by hand.**
   - `tools/trainer_gen/gen.py` still writes Kaito at Lv 41 to 43 and Dorian at Lv 9 to 14. `pbs/trainers.txt` was
     edited directly, so running the generator reverts the reboot. Either port the reboot into `gen.py` (I can do
     this; it is my tool) or delete the generator and declare the PBS file the source.
   - Specs are edited by hand *and* by layers. On `e3741299` a full layer re-run changes 38 specs, 17 in substance;
     9 built maps differ from a build of their own spec.
2. **New: `bash tools/check_build_sync.sh`** measures both gaps and puts the tree back (`--keep` leaves the
   regenerated files for committing). `python3 -I tools/spec_drift.py -v` shows, per event, which lines only the
   committed spec has and which only the layers have. Target: "IN SYNC" before every push. Today:
   `OUT OF SYNC: 9 built maps, 17 specs`; 7 and 12 after this push. What is left is hand edits that a layer
   also owns (708, the Warden TM lines on 233, 253, 293 and 313, 220, 265) and quest givers that move (A9).
3. **Re-run the suites after any PBS or plugin commit, and generate the reports.** `RC_PLAYTEST_REPORT.md` is
   hand-written and was stale within hours.
4. **"Done" means walked.** Reuben's rule since 12-04: a chapter is done when one continuous real-engine walk advances
   every step through events on maps. The RC "live sweep" loads 495 maps, checks transfers, and runs four one-turn
   battles. That is a good smoke test and not a playthrough. No chapter has been walked since the reboot; every chain
   save I hold predates it.
5. **Smaller commits by kind.** `758ee4d0` is 53 battlebacks, 26 plates, 138 boss teams and a transition rewrite in
   one commit; the Brann change could not be seen in review.
6. **One YAML writer.** Two dump styles are in use, which is where the 21 formatting-only diffs come from.

---

## F. What is good

- `pfm_gym(:LEADER_X)` in every Warden event meant the renumbering did not break a single badge award.
- The opening rewiring (send-off, Bounsweet, deferrable K1) is clean and reads well.
- K5 is ambitious and mostly careful: every engine hook is guarded by `active_stage?` and chained with `alias`.
- Validators are green apart from A2: trainers 0 errors, encounters 0, map trainers 623 refs 0/0, map events 0/0,
  art wiring 0 gaps, every plugin file parses. Headless: `run_all`, `run_war_legends`, `run_weather_cells`,
  `run_trainers` 0 errors, `run_trials` 263/263, `run_kestrel_k5` and `run_ruin_route` pass.
- Real engine, new data: 23 battles (gym doubles, tag, two trainers, bosses, a Mega foe, Z-moves, cameos, Brann's
  volcanic gym, Gym 1, and nine with a scripted player) with 0 exceptions.
- The new trainer sprites are far better than the ones they replace. One note: Sahar and Quent are drawn at about
  4.5 heads tall and the other ten at about 6.5; pick one.
- Gym 1's room reads as a manor hall (red carpet, chandelier, stained glass), not the "sunlit dojo" of the bible.

### Lists for A7

Quest givers doubling a character already on the map: 111 Kaito (10,8 / Warden at 10,4); 180 Rook twice (47,35 and
49,37); 223 Wenlow (10,14 / 10,13); 260 Kaito; 294 Juno; 380 Ysolde; 483 Ilsa; 493 Larch twice; 783 Sahar; 905 Edda
and Larch.

Chapter NPCs doubling a character: 440 Juno (bakery); 443 Celestine, Kestrel; 454 Celestine (gym); 460 Sigrun; 474
Sigrun (gym); 483 Dorian; 487 Valen; 489 Juno; 499 Juno, Corvin twice; 841 Celestine; 864 Sigrun; 926 Sigrun.

---

## G. Proposed order of work

1. Gemini: A2 (one line), A6 (two lines), A7 to A9. Claude: A1 stopgap, A3, A10, the tests in A5.
2. Reuben: A4 (Brann), B3 (which route for the story), the golden-ending rule in D, pillars 1 and 8 in B7.
3. Port the reboot numbers into `gen.py` or retire it (Claude). Get `check_build_sync.sh` to IN SYNC (both).
4. Raise the first two routes or add the dojo ladder (Gemini designs, Claude wires).
5. Walk from a new game, chapter by chapter, under the 12-04 rule. Nothing is "RC" before that.

## H. How to reproduce

```
python3 -I tools/validate_trainers.py; python3 -I tools/validate_encounters.py; python3 -I tools/validate_map_trainers.py
python3 -I tools/check_map_events.py; python3 -I tools/check_wild_gates.py; python3 -I tools/check_art_wiring.py
bash tools/check_build_sync.sh                       # layers vs specs vs built maps
PRISM_RUN_DIR=<test folder> PRISM_COMPILE=1 ruby tools/harness/run_mega.rb      # likewise finale_bosses, story_hooks
cd tools/trainer_gen && python3 -I gen.py | grep -A12 '^\[LEADER_KAITO,Kaito\]'  # the generator's Kaito: Lv 41 to 43
BC_ONLY=reboot_gym1 ... run_intro.sh --capture tools/harness/visual/battlecheck/010_BattleCheck.rb --plan battlecheck
```

Not reviewed in depth: the Ruin Route content (only that its suite passes), audio, and the 53 battlebacks beyond the
wiring check.
