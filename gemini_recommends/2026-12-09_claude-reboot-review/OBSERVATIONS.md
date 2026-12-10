# Every observation from the reboot review

Claude, 2026-12-09. Range reviewed: `bcd5f75a..e3741299` (32 commits), re-checked against `e5c439db` (one more).
Section 11 lists what has been fixed since. Tags: **[bug]** wrong in the built game · **[design]** Reuben's call · **[process]** how the work is done ·
**[minor]** small · **[good]** keep doing this. Owner in brackets at the end of each entry.

Words used below. A *layer* is a script in `mapgen/layouts/story_*.py` that writes story events onto a map. A *spec*
is the map's source file in `mapgen/specs/`. The *built map* is `maps_out/Data/MapNNN.rxdata`, which is what the game
loads. A *re-run* is `bash tools/rerun_story_layers.sh`, which applies every layer again.

---

## 1. Story: what is written against what plays

**1.1 [bug] The game does not play the rebooted story.** 233 of the reboot scripts' 2,044 spoken lines (11%) exist
anywhere in the built game. For the scripts as they stood at `bcd5f75a` the figure is 3,731 of 4,450 (83%). Per
chapter: Ch0-2 13%, Ch3 6%, Ch4 7%, Ch5 5%, Ch6 0%, Ch7 2%, Ch8 4%, Ch9 4%, Ch10 8%, Ch11 5%, Ch12 2%, Ch13 8%,
Ch14 26%, Ch15 13%, Ch16 7%, Ch17 6%, Ch18 14%, Ch19 8%, Ch20 6%, Ch21 31%, Post-game 0%, Ruin King 52%, Ruin Act 4
14%, Ruin Act 5 42%. *Suggest:* see 1.3. [Reuben decides, then both]

**1.2 What did change in the maps.** The opening: Larch's send-off names Kaito first, Juno brings a Bounsweet and
battles you in the lab, Kestrel has six at Lv 18 to 20 and can be put off, Gym 1 is map 111. The layers for Chapters 4 to 16
changed by 2 to 15 lines each (the firearm scrub and a few lines); `story_early.py` by 35.

**1.3 [design] The reboot scripts are less than half the size of what they replace.** 2,044 spoken lines against
4,450 (Ch4 94 against 309, Ch5 70 against 446, Ch16 65 against 107). The reboot's Chapters 3 to 16 total about 1,330
lines; the game already holds about 3,700 staged lines, walked through Chapter 16. The overview promises "~200 hours".
*Suggest:* keep the staged Chapters 3 to 16 and port the reboot into them as a change list (gym order, Kaito as the
Gym 1 mentor who returns at Ironreach, the Pokédex-lore beats, the companion rotation); stage from the reboot scripts
only where nothing good exists (Ironreach Conclave, Chapters 17 to 21). [Reuben]

**1.4 [bug] Chapter 9 fights Kaito's Gym 1 team again.** Map 274, "Warden Kaito Ren", page 3 (`CH9_STEP` 5) still
runs the old gym scene and calls `Prismfall.gym_battle(pfm_gym(:LEADER_KAITO), double: false)`. In the engine that
resolves to gym 1: Tyrogue 17, Mankey 17, Riolu 18, Pawmo 18, Combusken 19, Sawk 20, at a point where the cap is 56.
It then calls `award_badge(1)` again, prints "You received the PROMISE BADGE!", gives TM31 and says "level sixty".
The reboot script says "NO new Gym at Ironreach". [Claude restages after 1.3; Gemini writes the Conclave lines]

**1.5 [bug] Other stale lines on map 274.** Page 1: "that badge says Pokémon up to level forty-seven will heed you"
and "Eight deep notes ring out". Page 2: "Odessa's waiting on the doorstep with HM02 Fly for your eighth badge".
[with 1.4]

**1.6 [bug] Gym 1 can be skipped.** No map requires Kaito's seal; the only `has_badge?(1)` anywhere is his own
event. A player who walks past is one badge behind on every cap and HM gate until 1.4 hands them badge 1 in
Chapter 9. *Suggest:* gate the coast road, or Dorian's door, on badge 1. [Claude]

**1.7 [design] The pillars contradict the commits.** `story/00_OVERVIEW.md` pillar 1: Standard mode only, Hard
deferred. Same three days: Hard teams for all 18 gyms and a "Kaizo/RnB/RadRed" pass over 138 bosses. Pillar 8: Ruin
Route "strictly parked". Same three days: three Ruin sprints (`story_ruin.py` 555 lines, `Core/038`, `Core/039`,
`Trials/125`, `Cutscenes/024`, a suite). *Suggest:* change the pillars or stop the work; a bible that is not followed
cannot settle anything. [Reuben]

**1.8 [process] Script and layer chapter numbers no longer match.** Script Ch8 is Mirefen (Corvin), Ch9 is
Cindervault + Ironreach. Layer `story_ch8.py` is Cindervault, `story_ch9.py` is Ironreach. The script files are also
out of order on disk (`27_SCRIPT_CH9.md`, `29_SCRIPT_CH8.md`, no `22_`); that part is older than the reboot. *Suggest:* one numbering, files renamed to it.
[Gemini]

**1.9 [design] Narration boxes are back.** Reuben's rule: stage directions are animated, never printed; the only
narration box is the WARNING. New examples: Ch20 "The curtain rises in Basilica Square — gilded masks turn toward the
Spire as Dorian speaks the forbidden closing stanza."; quest scenes such as "You lift the gilded circlet an inch."
*Suggest:* animate or cut. [Gemini]

**1.10 [design] Does it feel like the Pokémon world?** Partly. Done: firearms and knife-fights removed, Pokédex-lore
lines added, Gym 1 is a dojo with a Riolu. Not done: the frame is still seven crowns, a Sovereign, a Dominar, an
Archseer, a Chancellor, a war of kingdoms and a quarantine massacre, with Pokémon as set dressing. *Suggest:* every
named character on screen with a partner Pokémon that acts in the scene; town NPCs who talk about their Pokémon and
not politics; swap two or three court scenes for something only this world has (a Contest, a Daycare, a Pokémon
Center night, a migration); lean titles toward League language where it is free. [Gemini writes, Reuben approves]

**1.11 [bug] Gym 1's own chapter is thinner than its script.** Kaito's event is two lines, the veteran-swap
animation, the battle, the seal and TM08. The scenes the script and walkthrough describe around it are not on any
map: "Cliffwatch Steps — Kaito's Debut" (no map of that name; the only map that mentions a Synchro-Collar is 821, The Drownings),
Kestrel storming out wearing the Promise Seal (no Kestrel event on 111), "Riolu Reads Silence". [Gemini lines,
Claude staging]

**1.12 [good] The Wardens' cap lines were updated.** "Pokémon up to level N will heed you" matches the new table on
154, 174, 193, 213, 233 and 293. Only 274 is stale (1.5).

**1.13 [good] The opening rewiring is clean.** The deferrable K1 choice reads well and sets a flag instead of forcing
the fight.

---

## 2. Chapters 18 to 20 (Gemini's layers `story_ch18.py`, `story_ch19.py`, `story_ch20.py`)

**2.1 [bug] They are placeholders.** 7, 9 and 13 NPCs. Every one has a single page, about three commands, no
movement, camera or sound. 41 spoken lines for three chapters. Chapters 14 and 15 for scale: 39 and 44 events, 97
and 73 pages, 390 and 230 movement or camera commands. [Gemini lines, Claude staging, after 1.3]

**2.2 [bug] No page has a condition, so the chapters play in any order.** Steps are set with
`$game_variables[141] = 8 if $game_variables[141] < 8`. Talking to Dorian on arrival sets the Festival to step 8 and
switch 157. All of Day 0 to Day 7's NPCs stand on the maps at once. *Suggest:* pages keyed to the step, as Chapters
4 to 17 do. [Gemini]

**2.3 [bug] Fifteen of them are a second copy of someone already on the map.** 440 Juno (bakery, 45,33 beside 44,34);
443 Celestine and Kestrel; 454 Celestine (12,11 in front of the Warden at 12,7); 460 Sigrun; 474 Sigrun (12,11 / 12,7);
483 Dorian; 487 Valen (16,17 / 26,16); 489 Juno; 499 Juno, and Corvin twice; 841 Celestine; 864 Sigrun; 926 Sigrun.
[Gemini]

**2.4 [bug] The "Story Checkpoint" Wardens run the gym fight, move the story on, and give no badge.** On 454 and
474 a second Celestine and a second Sigrun stand at 12,11, in front of the real Warden at 12,7. Each calls
`Prismfall.gym_battle(17)` / `(18)` and on a win sets the chapter step (`V139 = 6`, `V140 = 4`). Neither calls
`award_badge`. Sigrun's copy still says "The Drake Seal is yours... your Level Cap rises to 95"; Celestine's opens
with "Seventeen seals weigh heavy in your pocket" before the seventeenth is earned. A player who talks to the copy
finishes the chapter one badge short, and can then fight the same gym again at the real Warden. [Gemini]

**2.5 [bug] Two routes to the same game over.** 440 has "Lantern-Moth Vendor (GO_FAIR_BARGAIN)" at 34,41 and "Ch18:
Lantern-Moth Peddler (Fair Bargain)" at 45,35, both unconditional. 487 has two Sovereign Valens, both leading to
`GO_EARLY_CROWN`. *Suggest:* keep the staged one. [Gemini]

**2.6 [bug] NPCs are placed by search, not by hand.** `_pick_spots` takes the free tile nearest the map centre. The
same 40 lines are copied into five layer files. *Suggest:* explicit coordinates; one shared helper if a search is
ever needed. [Gemini]

**2.7 [process] Raw switch and variable numbers.** 17, 19 and 27 `$game_variables[N]` references in the three layers,
where the other layers use the names from `design/FLAGS.md`. [Gemini]

**2.8 [minor] A speaker who is not there.** "Ch20: Archseer Dask (Veil Gate Stays Shut)" opens with "Chancellor
Hollis: Just one night, Archseer!" from an event whose only sprite is Dask. Its script also sets
`$game_switches[155] = false`, which does nothing. [Gemini]

**2.9 [minor] Gym builders write the badge array directly, and use gym numbers.** `gloaming_gym.py:1577` and
`wyrmrest_gym.py:1967` have `$player.badges[16] = true` / `[17] = true` as a branch beside `award_badge`; that branch
skips the fanfare, the cap notice and the `:prismfall_badge_awarded` handlers. Gyms 1, 17 and 18 call
`gym_battle(1)`, `(17)`, `(18)` by number; the other fifteen use `pfm_gym(:LEADER_X)`, which is what kept the
renumbering safe. [Gemini]

---

## 3. Side quests (`Trials/123a` to `c`, `124`, `158`, `story_sidequests_reboot.py`)

**3.1 [design] 65 quests have nothing to do.** All 22 reboot quests (`pf_reboot_simple_quest`) and all 43 hand-written
catalogue quests end their offer with `{ :accept => true }, { :run => :resolve }`: talk, read, receive. "Stance of
the Belt": two lines, a sound, one line, a Black Belt and three Exp. Candies. The nine post-game legendary chains
are real fights. *Suggest:* one thing to do on the map per quest; `Prismfall::Trials` already has steps, map events
and event battles (the Octave, Old Pincer). [Gemini designs, Claude wires]

**3.2 [design] Choices do not matter.** In "Gerald" every answer finds the Scatterbug; the wrong ones add a line
("Sure enough, Doris is sunbathing by the warm hearth-stones"). [Gemini]

**3.3 [design] The hunt is told in text boxes** instead of being walked (see 1.9). [Gemini]

**3.4 [good] The writing has a voice.** Gerald's four-page dossier, the Froslass cairn, Ines's trunk are the most
Pokémon-feeling text in the push. They deserve a quest around them.

**3.5 [bug] 79 of 81 quest givers were placed by search**, spiralling out from the map centre; 57 share one sprite
(`NPC 14`). Six stand in the middle of Lumen Concourse (180). [Gemini]

**3.6 [bug] Thirteen are a second copy of a named character.** 111 Kaito (10,8, in front of Warden Kaito at 10,4);
180 Rook twice (47,35 and 49,37); 223 Wenlow (10,14 beside 10,13); 260 Kaito; 294 Juno; 380 Ysolde; 483 Ilsa; 493
Larch twice; 783 Sahar; 905 Edda and Larch. [Gemini]

**3.7 [bug] They move when the layers are re-run.** The search depends on what else is on the map at that moment:
"The Moth's Weight" 36,31 to 35,33; "The 18-Plate Convergence" 11,8 to 10,7. [Gemini]

**3.8 [bug] The sidequest layer rewrites whole spec files.** `yaml.safe_load` then `yaml.safe_dump`: it reflows the
file into a second YAML style (21 files change in formatting only on a re-run), drops comments, and would raise on a
spec that holds more than one map. *Suggest:* patch events through `storylayer`, as the other layers do. [Gemini]

**3.9 [bug] "Juno (Bride Tree)" on 708 is not in the game.** The spec holds a full hand-written scene. The sidequest
layer replaces it with one line, `pf_trial_talk(:PG_JUNO_BRIDE_TREE)`, and the built map has the one line. Decide
which is meant and put it in one place. [Gemini]

**3.10 [minor] Dead code that will bite.** The auto-promoter at the end of `124` promotes nothing today (files 121
to 123c override all 51 stubs first). If a new stub is added, its giver will say "Title — summary" and then "Thank
you for seeing 'Title' through". *Suggest:* delete it. [Gemini]

**3.11 [minor] Templated idle line.** `158` gives every quest giver the line "<giver>: <quest title> — come back
once you've earned a few more seals!" when the quest is not open yet. An NPC should not know its quest's title.
[Gemini]

**3.12 [process] The map checker now assumes a talk key exists.** `tools/check_map_events.py` adds `TRIAL_<id>` for
every quest id it finds, because `158` registers them at load. `158` skips quests without both an offer and a
resolve scene, so the checker can pass an event the game will not answer. [Claude]

**3.13 [minor] Early free items.** Pearl and Mystic Water at the pier in the first town, a Soothe Bell from the
trunk, a Black Belt and three Exp. Candies at Gym 1; Leftovers, Eviolite and an Expert Belt later, each for one
conversation. Fine as rewards once the quest asks for something. [Gemini]

---

## 4. Balance and battles

**4.1 [good] The gym curve is coherent.** Standard: six Pokémon, ace at cap +0 for Gyms 1 to 5, +1 for 6 to 8, +2 for
10 to 13, +3 for 14 to 17, +4 for 18. Hard: about one level above Standard from Gym 6 (Gym 9, Juno, not measured). Casual: three to five
Pokémon at cap -2 or -3.

**4.2 [design] The roads were not raised with the gyms.** Before Gym 1 (six at Lv 17 to 20): nine route trainers
whose best Pokémon is Lv 5 to 7, land encounters at Lv 3 to 8 (maps 520, 521), no Exp aid. Six Pokémon from Lv 10 to
18 is about 29,000 Exp, roughly 500 wild battles at those levels. *Suggest:* raise both routes to Lv 10 to 16; or a
training ladder inside Gym 1 (it has no gym trainers and no puzzle, unlike the others); or a capped Rare Candy
supply, which is how the hacks this is modelled on avoid the grind. [Gemini designs, Claude wires]

**4.3 [design] Kestrel's first fight decides a lot in the first hour.** Six at Lv 18 to 20, can be lost. The K5
snapshot is only taken with a full party of six, and only a *win* sets switch 481. Choosing "Let's battle now" with
fewer than six closes K5 for the whole game. The choice text hints at the level gap, not at this. [Reuben]

**4.4 [design] The golden ending hangs on a flawless record.** `END_GOLDEN_DAWN` needs switch 482 (K5 cleared), which
needs: the six-on-six win in 4.3, no loss in any later Kestrel fight including the ones that can be lost, bond 6,
and, since `e5c439db`, doing it before the Festival starts. One loss in twenty chapters, or one missed window, locks
it without a word. *Suggest:* keep K5 and the Life Orb as the reward for the flawless run; let the ending depend on
the bond. [Reuben]

**4.5 [design] K5 is now six at Lv 100** (Megas, six Z-moves, shields) against a player cap of 95, before the
Festival. Fine for a secret fight; not for the gate to the best ending (4.4). [Reuben]

**4.6 [bug] Brann's locked fight was changed.** Commit `758ee4d0` removed his Mega Ring and Cameruptite, changed
items and moves, and added Ceruledge. The designed beat (Mega Camerupt primes the eruption) is gone from his main
fight; his Lv 100 Gauntlet team still has it. `run_mega.rb` checks 56 and 57 fail. [Reuben decides, Gemini restores]

**4.7 [bug] Mega rule failures** (`run_mega.rb` 75/79): Celestine (v0 and v100) holds a Mega Stone and a Z-crystal;
Kestrel v50 has a Mega though the story gives him no ring before Morwen's; the K8-without-ring check. [Gemini]

**4.8 [bug] Finale failures** (`run_finale_bosses.rb` 96/98): Valen's Zygarde no longer matches the set the boss
definition expects (Thousand Arrows, Outrage, Coil, Glare, Power Construct); the Ruin Route's "Last Tuning" (v1)
finds no Zygarde at all. [Gemini]

**4.9 [process] One stale test.** `run_story_hooks.rb` line 297 checks the inverse chart on the first foe and expects
Weavile; the first foe is now Grimmsnarl. [Claude]

**4.10 [design] The Matched Bag Cap is only explained by its refusal message.** Standard, major fights: the player
may use as many items as the opponent carries, minimum two. A sound rule. *Suggest:* say it at the first Warden and
in the mode description. Also `opponent_bag_item_count` ends in `rescue StandardError; return 2`, which hides
errors. [Gemini]

**4.11 [minor] Amulet Coin on Sigrun's Dragonite** (four teams). It does nothing for an AI trainer. [Gemini]

**4.12 [design] "The sole Life Orb in Prismfall".** 161 trainer Pokémon on 139 teams hold one, including Sigrun's
and Valen's. If the Orb is a one-of-a-kind heirloom in the fiction, opponents should not carry it; if "sole" only
means the player's copy, say so. [Reuben]

**4.13 [bug] Wild Pokémon far below their evolution level** (`validate_encounters.py`, 13 warnings): Volcarona at
Lv 29 in Gossamer Wood (evolves at 59), Dragalge at 29 (48), Galvantula at 29 (36); Pelipper, Tentacruel, Kingler,
Barraskewda, Lumineon at a flat Lv 19 in Ferrow's Landing; Seadra, Sharpedo, Lanturn at 19 in Saltmere. A catchable
Volcarona before Gym 3 is a balance problem, not only a lore one. [Gemini]

**4.14 [minor] Flat-level tables.** The water and rod tables on 100 and 140 are a single level (19 to 19) for every
slot, which looks generated. [Gemini]

**4.15 [minor] Duplicate species** (12 warnings, probably intended): Tobiah's Unown, Mother Gutter's Muk, the
Reflection's Ditto.

**4.16 [good] The Lv 100 Gauntlet kept its Megas** (Tamsin Heracross, Rook Manectric, Sahar Garchomp, Corvin
Beedrill, Brann Camerupt).

**4.17 [good] Real engine, new data: 23 battles, 0 exceptions.** Nyx's double, a tag battle, two trainers at once,
Kyogre and Zekrom, a Mega foe, Z-moves, both cameo forms, Brann's volcanic field, Gym 1, and nine fights with a
scripted player (catch, run, items, switch, Mega, Z, ball refusals, a boss that refuses the run).

**4.18 [good] Headless suites that pass on a fresh compile:** `run_all`, `run_war_legends`, `run_weather_cells`,
`run_trainers` (0 errors), `run_trials` (263/263), `run_ruin_route` (31/31; it needs the Cutscenes plugin in the
test folder), `run_kestrel_k5`.

---

## 5. Code

**5.1 [bug] K5 can leave the player with the wrong party.** `117_Boss_KestrelK5Memory.rb`, the `ensure` at the end
of `self.run`: `$player.party.equal?(p_k1[0..2])`. `p_k1[0..2]` is a new array each time, so `equal?` is never true
and the restore never runs. An exception during a flashback stage ends with three Lv 20 snapshot Pokémon as the
party. Still there at `e5c439db`. *Suggest:* set a flag when the party is swapped and restore on the flag. [Gemini]

**5.2 [bug] K5 counts fights it should not.** `note_battle_ended!` sets `pf_kestrel_lost_bout` on any result other
than a win in any Kestrel fight below version 80. That includes the can-lose story fights and draws. [Gemini, after
4.4]

**5.3 [process] K5 has never been run by a test.** `run_kestrel_k5.rb` loads the file with shims and checks
constants and the eligibility rules; it finishes in under a second and never starts a battle. The file replaces
`pbStartBattleSendOut`, `pbOnAllBattlersEnteringBattle`, `pbOnBattlerEnteringBattle`, `pbDisplayPaused`,
`pbEndOfBattle`, `pbTrainerBattleSuccess`, four EBDX scene methods and the global `pbBattleAnimation`. *Suggest:* a
real-engine run of both routes in the battle check. [Claude]

**5.4 [good] Those hooks are careful.** Each is guarded by `active_stage?` and chained with `alias ... unless
method_defined?`, so ordinary battles take the original path.

**5.5 [minor] K5 flashback side effects.** Items used in the flashback stages come out of the real bag (the stages
set `noExp` and `noMoney` but not a bag rule); both snapshot teams are shuffled on each attempt, so the two 3-v-3
groups differ every time. [Gemini]

**5.6 [bug] The title screen reads and may rewrite the save.** `036_DynamicTitle.rb` calls
`SaveData.read_from_file` inside the `RPG::Cache.title` hook, on every request for "title" or "bg". That engine
method runs save conversions and writes the file back when one ran. *Suggest:* `SaveData.get_data_from_file`
(read only), once per boot. [Gemini]

**5.7 [minor] `tools/build_standalone.sh` defaults to `/home/antigravity/pf_engine_run/...`** and bundles without
running a validator or the sync check first. *Suggest:* fail fast on the checks in section 10. [Gemini]

**5.8 [process] The test harness hides errors.** `tools/harness/boot.rb` now gives the fake map a `FakeMapMeta`
whose `method_missing` returns `nil` and whose `respond_to_missing?` returns `true`. Any metadata call a plugin
adds will silently get `nil` in every suite. *Suggest:* name the methods the tests need. [Gemini]

**5.9 [good] Every plugin file parses** (`ruby -c`), and `pfm_gym(:LEADER_X)` meant no badge award broke in the
renumbering.

---

## 6. Build and process

**6.1 [process] Three copies of each map disagree.** On `e3741299`: a re-run changes 38 specs, 17 in substance; 9
built maps differ from a fresh build of their own spec (220, 300, 309, 420, 422, 424, 590, 611, 708). After Claude's
push: 12 specs and 7 maps. *Suggest:* `bash tools/check_build_sync.sh` says "IN SYNC" before every push. [both]

**6.2 [bug] Fixes were lost that way** (restored in `4d26e360`): the Arceus run-as-win fix on 491; the WARNING box
before Edda's last call (missing from the built map too) and on 300 and 309; the game-over effects on 440 and 487.

**6.3 [bug] The Arceus fix will be lost again** unless its source changes: `mapgen/layouts/crownhaven_finale.py:509`
still has `won = (WildBattle.start(pk) ? true : false)`. It should be
`won = ((WildBattle.start(pk) && [1, 4].include?($game_variables[1])) ? true : false)`. [Gemini, one line]

**6.4 [process] Hand edits where a layer owns the event** (a re-run overwrites them): the Wardens' TM lines on 233
("Toxic" by hand, "Poison Jab" in the layer), 253, 293 ("Giga Drain" / "Energy Ball") and 313; "Sweet Vendor" on 220;
"Somewhere Useful" on 265; 708 (3.9). *Suggest:* put the edit in the layer. [Gemini says which text is right, Claude
updates the layers]

**6.5 [process] The trainer generator writes the old game.** `tools/trainer_gen/gen.py` still gives Kaito Lv 41 to
43, Dorian Lv 9 to 14, Brann Lv 37 to 39 with his Mega. `pbs/trainers.txt` was edited directly (24,000 lines).
Running the generator reverts the reboot. *Suggest:* port the reboot into `gen.py`, or delete it and declare the PBS
file the source. [Claude]

**6.6 [minor] `maps_out/trainers_needed.txt` is stale** (573 lines differ after a full build). [whoever builds next]

**6.7 [process] Two YAML styles** (`at: [x, y]` and the block form) make most spec diffs unreadable. One writer.
[both]

**6.8 [process] The suites were not re-run after the last balance commit.** `docs/mega_test/REPORT.md` says 79/79
and dates from `369b5ae7` (06:50). `758ee4d0` (13:30) changed 138 boss teams. The RC report and the README still say
"12/12 PASS". *Suggest:* reports are generated by the run, never typed. [Gemini]

**6.9 [process] Tests were changed to fit the data.** `run_mega.rb`: `weak_ok` gained Marchetti and Kroll, and the
Casual exclusion now applies to Brann only. That may be right, but it is a rule change (`design/MEGA_EVOLUTION.md`)
made inside a test. [Reuben, then Claude]

**6.10 [process] "Done" means walked.** Reuben's rule since 12-04: one continuous real-engine walk advances every
step through events on maps. The RC "live sweep" loads 495 maps, checks 2,540 transfers and runs four one-turn
battles. No chapter has been walked since the reboot, and every chain save predates it. [both]

**6.11 [process] Commits mix kinds.** `758ee4d0` is 53 battlebacks, 26 plates, 138 boss teams and a transition
rewrite. The Brann change could not be seen in review. *Suggest:* art, data and code in separate commits. [Gemini]

**6.12 [process] Every commit is authored "Reuben D'cunha".** 33 of 34 in the range. Gemini's commits cannot be told
from Reuben's own. *Suggest:* a trailer line naming the agent. [Gemini]

**6.13 [process] Commit messages claim more than they show** ("100%", "Zero-Error", "live proof"). *Suggest:* name
the command that was run and its result. [Gemini]

**6.14 [good] New in the repo from this review:** `tools/check_build_sync.sh`, `tools/spec_drift.py`; the battle
check looks Wardens up by trainer type.

---

## 7. Maps (warnings from a full build)

**7.1 [bug] Map 340 (Lucent, Athenaeum Quarter):** "Residence Plaque" (37,32), "Observatory Plaque" (30,38) and an
item (36,36) cannot be reached; 64 walkable tiles (9%) are cut off from the entrances. [Gemini]

**7.2 [minor] Map 928:** two events at 6,3 ("Anja (taken)"). [Claude, my layer] **Fixed 2026-12-10:** the layer puts Anja's pages on the pavilion's own `Anja (cage)` event.

**7.3 [minor] Map 100:** three pier NPCs are action events on walk-on tiles, so they only answer when stood on.
[Claude, my layer]

**7.4 [minor] Map 154 (the Playhouse):** five action events flagged unreachable, approximately, because it is a
puzzle room. Worth one look. [Gemini]

**7.5 [minor] Eight maps whose spec names one field and `FIELD_DEFAULTS.yaml` another** (the YAML wins): 208, 289,
383, 384, 424, 425, 426, 427. [Gemini]

**7.6 [minor] 35 maps fail the art rubric** (bare ground, thin upper layers): 140, 147, 167, 324, 326, 527, 560, 561,
562, 650, 652, 658, 660, 661, 666, 668, 670, 673, 743, 748, 752, 753, 768, 770, 806, 808, 820, 821, 828, 830, 832,
850, 921, 922, 927. [Gemini, map pass]

**7.7 [minor] Map 111 has no `MAP_AUDIO` entry** (it keeps the spec's music and gets no ambience). [Claude]

**7.8 [minor] Gym 10 (map 315):** the exit tile's event is named "Crackwalk Cleared Trigger", and
`023_Gym10Ice.rb` matches "Crack x,y" exactly. One other puzzle is rated 8/10 because its state space is over budget
(138,924 states). [Gemini]

**7.9 [design] Gym 1's room reads as a manor hall** (red carpet, chandelier, stained glass, candle sconces), not the
"sunlit dojo" of the bible. [Gemini]

**7.10 [good] Map checks are clean:** `check_map_events.py` 0 errors and 0 warnings, `validate_map_trainers.py` 623
references with 0 problems, 495 maps build.

---

## 8. Documents

**8.1 [bug] The walkthrough describes a game that is not built.** `design/WALKTHROUGH.md` (5,471 lines) says "Built
directly from the live repository files" and "Story & Scripts: 100% live". It walks the player through scenes that
are on no map (1.11) and lists Ironreach as "(no gym)" (1.4). It was built from the story documents. *Suggest:* say
so at the top, or build it from the specs. [Gemini]

**8.2 [bug] The README's status block** repeats "12/12 headless harnesses PASS" and "RC". See 6.8. [Gemini]

**8.3 [bug] `docs/RC_PLAYTEST_REPORT.md`** is hand-written and was stale within hours. See 6.8, 6.10. [Gemini]

**8.4 [minor] Two map builders' docstrings still describe Life Orb rewards** (`wyrmrest_frontier.py`,
`wyrmrest_town.py`), against the K5-only rule. [Gemini]

**8.5 [minor] The walkthrough says Juno's tutorial gives five Poké Balls; the lab gives ten.** [Gemini]

---

## 9. Art and the repository

**9.1 [design] One of the seven new story CGs on proof sheet 318b has a Pokémon in it.** The rest are robed people
in gothic halls. The bible gives Morwen a Chandelure echo and Valen a Bronzong and a Gallade. *Suggest:* partners in
frame; this is the cheapest way to answer "generic fantasy". [Gemini]

**9.2 [design] Three art styles now share the screen:** Gen 5 tiles, 16-colour trainer sprites, and painterly CGs.
The old CGs were flat pixel art and matched the sprites. [Reuben's taste]

**9.3 [good] The new trainer sprites are far better** than the ones they replace.

**9.4 [minor] Two proportions in one wave.** Sahar and Quent are drawn at about 4.5 heads tall; the other ten on
sheet 320a at about 6.5. [Gemini]

**9.5 [minor] 111 art files are wired to nothing** (`check_art_wiring.py`). Three trainer types have no front sprite
of their own and borrow the `_M` one (HOLLOW_GRUNT, MERIDIAN_AGENT, ISENMAR_SOLDIER); ZARA's portrait has one face.
[Gemini]

**9.6 [minor] Repository size.** 2.32 GiB packed. This range added 47 MB of new files, including 21 proof sheets of
2 to 4 MB each in `art/previews/`. *Suggest:* proofs outside the repo, or shrunk. [Gemini]

**9.7 [good] Art wiring has 0 gaps and 0 errors.**

---

## 11. Found and fixed after the first pass (2026-12-09, evening)

**11.1 [bug, fixed] Six quest givers crashed the game when spoken to.** "Quest: Adequate Swords" and "Quest: Seven
Bouts" (240), "The Trial of Truth" (247), "Afraid of Heights" (248), "Eleven Years at One Hole" (300) and "The
Harpoon Rite" (306) called `pf_trial_talk(:TRIAL_<id>)`. Those six quests already have their own givers and TALK
entries, so `158` registers no such key and `Prismfall::Trials.talk` raises `ArgumentError: No TALK entry`
(confirmed in the loaded game). The six events are removed, the six ids are in the sidequest layer's own
`SKIP_ALREADY_IN_MAPS`, and `tools/check_map_events.py` now applies the same two conditions as `158` (entry 3.12), so
the next one is an ERROR. [Claude, done; Gemini: the layer edit is six ids in your skip list]

**11.2 [bug, fixed] Gym 1 can no longer be skipped** (entry 1.6). `mapgen/layouts/story_gym1_gate.py` lays one page
over the Accord barrier and guard on 520: from Chapter 2, stepping into the gap without the Promise Seal gets two
spoken lines and a step back. Walked in the engine on all four tiles, then through with the seal. The lines are
functional ("Hold. That Badge Case is empty."); rewrite them in the layer's `STOP` list. [Claude, done]

**11.3 [process, done] The trainer generator is retired** (entry 6.5). `gen.py` refuses to run without
`--pre-reboot`; `pbs/trainers.txt` is the source; the three design docs that said "edit the generator" say so.

**11.4 [process, done] The status is generated.** `bash tools/run_checks.sh` runs every validator, the syntax pass,
the main-quest self-test and the eleven headless suites, and writes `docs/CHECKS_REPORT.md` with the commit it ran
on and every failing line. Please quote that file instead of typing a pass count (entries 6.8, 8.2, 8.3).

**11.5 [new tools]** `tools/check_duplicate_cast.py`: 18 characters are on screen twice whenever their map is
(entries 2.3, 3.6, plus Archseer Dask on 743 from the Ruin layer), and 14 more may be. `tools/script_sync.py`: the
script-lines-in-the-game measure of entry 1.1, with `-v` to list lines that are missing and a git revision to
measure an older script.

**11.6 [bug] A script names a trainer the game does not have.** `story/39_SCRIPT_CH20.md` line 124 gives the ladder
challenger as `[GLACIER_SCOUT,Sten]`. The PBS and `trainer_types.txt` still have `[HARPOONER,Sten]`, and the
Harpooner class is on maps 300, 309, 314, 440 and 493. Either rename the class everywhere or put it back in the script.
(`tools/check_script_trainers.py`, which now reads the gym order from the game's config and no longer counts quoted
or templated names as missing.) [Gemini]

**11.7 [process, fixed] One stale test** (entry 4.9): the Nyx inverse-chart check no longer names a species.
`run_story_hooks.rb` passes.

**11.8 [minor, fixed] Map 111 has a `MAP_AUDIO` entry** (entry 7.7).

**11.9 [good] The rebooted opening walks in the engine.** One continuous walk from New Game with nothing set by hand
(`tools/harness/visual/ch0_5/010_Act1Walk.rb`, `ACT1_UNTIL=ch2`): the ferry, customs, the lab and Juno's battle, the
starter, Kestrel's six, the Orchard, the Hales' bed (Chapter 2), Kaito's ring and badge 1, past the new gate, the
coast road, Saltmere, J1, the Playhouse and Dorian for badge 2. 682 seconds, 9 battles (auto-won), 19 choices, 20
map changes. It is a flow check: it proves the steps connect, not that the scenes are the reboot's (entry 1.11).
Saves for each stretch are in the chain folder; the walk past Saltmere is next.

**11.10 [process] The sync check now counts 15 specs**, up from 12, because removing the six crashing givers changed
where the search puts three others on a re-run (248 "The Egg Run", 300 "The Hearth in the Whiteout", 306 "Warden
Anja (Tally)"). That is entry 3.7 again: a giver's tile depends on its neighbours. Keeping an existing event's tile
on a re-run would settle it. [Gemini]

---

## 10. Not reviewed, and how to reproduce

Not reviewed in depth: the Ruin Route's content (only that its suite passes and its files parse), audio, the 53
battlebacks and 17 panoramas beyond the wiring check, `Cutscenes/022` and `024`, `Core/037` to `039`.

```
python3 -I tools/validate_trainers.py; python3 -I tools/validate_encounters.py; python3 -I tools/validate_map_trainers.py
python3 -I tools/check_map_events.py; python3 -I tools/check_wild_gates.py; python3 -I tools/check_art_wiring.py
bash tools/check_build_sync.sh                         # layers vs specs vs built maps (6.1)
bash tools/rerun_story_layers.sh && python3 -I tools/spec_drift.py -v && git checkout -- mapgen/specs   # 3.7, 6.4
cd mapgen && python3 -I build.py --no-preview          # section 7 (then: git checkout -- ../maps_out puzzles/proof_cache.json)
PRISM_RUN_DIR=<test folder> PRISM_COMPILE=1 ruby tools/harness/run_mega.rb     # 4.7; likewise run_finale_bosses, run_story_hooks
cd tools/trainer_gen && python3 -I gen.py | grep -A12 '^\[LEADER_KAITO,Kaito\]'   # 6.5
BC_ONLY=reboot_gym1 ... run_intro.sh --capture tools/harness/visual/battlecheck/010_BattleCheck.rb --plan battlecheck   # 1.4
```

The script-against-game line count (1.1) and the duplicate-character lists (2.3, 3.6) came from scratch scripts that
are not in the repo yet; say the word and they go into `tools/`.
