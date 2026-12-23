# To-do: plan-quota work (not usage credits)

**The rule (from Reuben):** usage credits are only for story progress: new chapter scripts, plus the key-events GIF after each one. Everything on this list waits for **plan quota** (the agents resume after the weekly reset, Wed Nov 25, 10am PT). Don't spend credits on it.

**Who reads this:** Claude, the Claude agents, **Gemini** and Reuben. It's the one list. Tick items off (`[x]`) in the same commit that does them. Add new deferred work here, not in a new file. The detail stays in the linked docs.

**Gemini:** the items marked **(Gemini)** are yours. The rest are for Claude's agents, so please don't start them. If a recommend adds work for later, the verdict in `gemini_recommends/REVIEW.md` puts it on this list.

---

- [x] 2026-12-22 evening: maps load 3–30× faster (`design/PERFORMANCE.md`, Core 077); the battle info screen (Core 076);
  four played game overs restored and `pf_warn` off (`story_gameovers.py`); every story layer re-run and in step with the
  specs; the Beauty Contest live. **(Gemini)** slices in the play build, the info screen's look (REVIEW 27).

- [ ] **The Ruin route past Renegade's ten hours** (Reuben, 2026-12-22; `design/RUIN_ROUTE.md`). Done: counted and measured;
  the old story's leftovers off it; the Wardens' last stands on it; nobody holds back (Bosses 134: a rule from the story for
  everybody, Hard teams and Hard's thinking on Standard, four and four in Ch19-20). Done 2026-12-23: the patrols (Core 088); the guardian of the Dread Plate (Bosses 137); every other Plate has one. The robbed kingdoms' road trainers come back (Core 089). **(Gemini)** the lines in Bosses 134 (REVIEW 29).
- [ ] **Ruin's new outline** (Reuben, 2026-12-22; `design/RUIN_OUTLINE.md`). Done: the tipping point (Core 079: five offers from
  Vex, the five people they hurt, three friends who notice, the gate at the Veiled Throne). **(Gemini)** Chapters 12-16 rewritten
  so nobody knows, the crew, Tessa's, Mila's and Harlan's playable sections (REVIEW 31). Next, Claude, as scenes land: Vex's
  and Daro's Ruin fights, the crew beside you, guardians.
- [x] **The decisions of Acts I to III** (Reuben, 2026-12-23: "fix these first"; `design/WHO_YOU_BECOME.md`): six problems, forty contradictions
  (`story_zzz_who_you_become.py`, Core 085, 052, 086; `run_who_you_become.rb`, `back_button.py`). **(Gemini)** the lines and the throne's staging (REVIEW 36).
- [x] **Chapters 13 to 18 staged** (2026-12-23): no narration boxes before Chapter 19, both routes. **(Gemini)** the lines, and what to draw (REVIEW 38). Chapters 19 and 20
  followed the same day.
- [x] **The Festival's web, and who came to watch** (Reuben, 2026-12-23; `design/FESTIVAL_WEB.md`; Core 082-084, 087): 29 people can enter, your story draws four; 19 more in the seats. Casual tuned
  to the usual 80-90%. **(Gemini)** the lines, portraits for Kael and Yrsa, seats on 491 (REVIEW 39).
- [x] **Acts I to III staged** (2026-12-23): 23 scenes, every line kept, filmed. Chapter 19 too. Boxes left: none.
- [x] **Chapter 20 staged** (2026-12-23), both routes: the arena, the Plates (Core 090), the last fight, and an epilogue at Ferrow's Landing. The endings themselves still wait for Reuben;
  the Plates, the stage and the choirs are for whichever they are. **(Gemini)** REVIEW 41.
- [x] **Every new-story scene played down every answer** (`tools/harness/run_every_scene.rb`, a check) and filmed (`rb_ch1/120_EveryScene.rb`).
- [x] **Chapter 11's own decision:** Mila's broadcast (`:ch11_broadcast`). **(Gemini)** the lines (REVIEW 38).
- [ ] **Chapters 3, 5 and 7 have no decision of their own,** only Vex's. They're Reid's, Solis's and Brann's chapters; they may not need one.
- [ ] **How it could end** (Reuben, 2026-12-23; `design/ENDINGS_PITCH.md`, and a Claude Doc he can comment on). Pitched, **waiting for his answer.** It replaces
  `design/ENDINGS_WRITTEN.md`. If yes: the Full House's night (a clock, sending people, borrowed Pokémon in a fight), Page Four, the walk, Ruin's grass; **(Gemini)** the scenes and the old white Pokémon.
- [ ] **The three routes** (Reuben, 2026-12-23; `design/ROUTES.md`, a draft; what it rests on: `design/CHOICE_STUDY.md`,
  `design/READING_LEDGER.md`). **Waiting for Reuben's three answers.** Then, Claude: the gate in Ch13, the two forks (Ch10, Ch12),
  the wild tables, Tessa's Seaking, the Festival web's favourites, three last fights, the post-game states, tests that walk all three.
  **(Gemini)** Acts IV and V per route, Ch20's endings. Parked meanwhile on `wip/routes-and-festival`.
- [x] **Every ending and how to reach it** (Reuben, 2026-12-22): `design/ENDINGS.md`. Overtime off the Ledger's count.
- [x] **Later characters, fought early** (Reuben, 2026-12-22; `design/EARLY_FACES.md`, Trials 020): six optional fights in
  Ch3, 5, 6, 8, 10 and 11. **(Gemini)** lines, staging, and the off-screen ones (REVIEW 30).

## 0. Reuben's twelve (2026-12-19)

Split in `gemini_recommends/REVIEW.md` (2026-12-19, afternoon).

- [x] 1. No nerfs: Styr, Eskil, Snowy Mountain, the Wyrmspine and Rift road teams restored.
- [x] 2. Gyms 13–18 played blind (`070_GymBlind.rb`, `design/GYMS_13_18_BLIND.md`). **(Gemini)** Statue Court
  walk-past (472), Twin Naves bell (391), press-room skip (412), the Sexton's skip label (390), Kestrel on the plaques.
- [x] Shedinja: `run_shedinja.rb` (a check), 11 teams fixed. The Trio Keepers (Bosses 125). **(Gemini)** placement,
  people, lines, sprite, prize.
- [x] 3. The walker's Chapter 9 hop (635 → 692) walks clean.
- [x] 4. The Eighteen (`design/THE_EIGHTEEN.md`, Bosses 122). **(Gemini)** names, sprite, staging.
- [x] 5. No warnings before a game over; chapter saves (Core 056); eight battle game overs (Core 058).
  **(Gemini)** their words; the three `WARNING:` lines out of 433, 491, 920; six choice game overs for Acts I–III.
- [x] 6. The old story off reboot saves (Core 057, `tools/audit/reboot_retire.py`, a check).
- [x] 7. The rival's memory: the Festival semifinal past against present (Bosses 123). **(Gemini)** the transition.
- [x] 8. Passwords reachable in play, all tested, five new (Core 020); the Ledger keeps the reboot (Core 059).
- [x] 9. The Tracker (Core 060). **(Gemini)** its menu and HUD wording, an icon.
- [x] 10. Roamers (Core 061); twenty-two gifts and statics (Trials 143, `story_zzz_gifts_statics.py`). **(Gemini)**
  the givers' lines and sprites. The post-game now opens on a good reboot ending (Core 059) and its old-plot pages are
  retired (Core 057 `POSTGAME`). **(Gemini)** new lines for those pages if wanted.
- [ ] 11. The hidden village is the hub town (Reuben 12-19: "kinda like treasure town from pmd"): systems built
  (Core 062/063, `design/HUB_TOWN.md`). **(Gemini)** its name, map off Gossamer Wood (524), people, ninja classes,
  the five parts' scenes. Then Claude: trainers, quest steps, the Froakie, prizes.
- [x] 12. (rooms built by Gemini 12-20, registered and checked: `tools/audit/extra_rooms.py`, 0 failures) Six optional puzzles designed and proved (`design/PUZZLES_EXTRA.md`, `mapgen/puzzles/extra.py`); Reset
  Puzzle in the pause menu. **(Gemini)** the six rooms' maps. Then Claude: register them, built-map proofs, rewards.
- [x] 13 (12-19 night). The walker's late gyms solved with no skip (080); every rival's Festival match past against
  present, Mila's past the first battle beside her (Bosses 123).
- [x] 14. Every gym (2–18) walked blind with no skip at all (`070_GymBlind.rb`, `RB_BLIND_NOSKIP=1`,
  `design/GYMS_BLIND_NOSKIP.md`): through by trial alone 2, 10, 16; all work without a skip (proofs, solved walks).
  **(Gemini)** the two walk-pasts still open: Gym 14's Bell 1 (391), Gym 18's Statue Court gate (472).

## 00. The story reboot, Rev 2.1 (2026-12-15)

The story is `gemini_recommends/2026-12-15_story-reboot-act1-to-3/PROPOSAL.md` (Rev 2.1, Acts I–V, Chapters 1–20). It
replaces `story/00_OVERVIEW.md` and the old chapter scripts once the cut-over lands. Act I is built from
`design/REBOOT_ACT1_BUILD.md`.

- [x] Rev 2.1 written (Claude's analyses folded in); the tide (`051_Tide.rb`), the choice tallies (`052_RebootTallies.rb`),
  the Hamish rename.
- [x] **(Gemini)** The Rev 2.1 maps: 149, 155, 529, 569, 635, 733, the shrine-18 re-dress on 880.
- [x] Their links (`story_reboot_links.py`): the tide benches and cave mouths on 146, the Ore-Bridge from 7 badges on 602
  and 634, the Old Claw on 155; the cave's wild tables; the Act I cast's trainers (Hard and Casual variants, legal sets).
- [x] The trainer bands: 60 off-band trainers moved into their segment's band (`tools/audit/trainer_bands.py`: 0 of 469).
- [x] `design/ROUTES.yaml` and `design/FLAGS.md` (V150–V153, the tide's map flags) carry the reboot's maps and state.
- [x] **(Gemini)** `story/50-53_REBOOT_SCRIPT_CH1-4.md`, and the six questions at the end of the build sheet (delivered
  2026-12-15, `2023441e`; the answers are in the Chapter 1 script's header).
- [x] **(Gemini)** Art: Reid, Tessa, Mila, Roman, Ilana, Vex, Hollis, Solis, Orin, Mina (delivered 2026-12-16: 49 assets double-synced — 9 portraits, 9 B2W2 16f fronts, 4 POV 5f backs for Reid/Tessa/Mila/Roman, 18 OWs, 9 VS busts; wiring proposal in `gemini_recommends/2026-12-16_reboot-cast-art-wave/PROPOSAL.md`; `check_art_wiring.py`: 0 errors).
- [ ] Act I layers, one per chapter (`story_reboot_ch1.py` …), with a chain walker each. **Chapter 1 done 2026-12-16**
  (`story_reboot_ch1.py`, walked New Game → Chapter 2 by `tools/harness/visual/rb_ch1/010_RebootCh1Walk.rb`, S195 on).
  Every side quest built and walked (`RB_SIDE=1 ACT1_HOUR=22`): #3, #5, #6, #7, #8, #10, J0, Octave #1.
  **Chapter 2 done 2026-12-16** (`story_reboot_ch2.py` + `gen_loomhouse.py`'s lobby cut, walked from Chapter 1's end save
  to the north gate, `ACT1_FROM=ch2`; the shrine's three ways out walked: the ledger, the ambush, a patrol's sight line;
  side: #9, the wreckers' cache (at night), #13, #12). Chain save `rb_ch2_end.rxdata`.
  **Chapter 3 done 2026-12-16** (`story_reboot_ch3.py`, walked from Chapter 2's end save through Gym 3 to Chapter 4,
  `ACT1_FROM=ch3`; side: #14, #15, #17, #16, #1, #4 and the Coastal Packet). Chain save `rb_ch3_end.rxdata`.
  **Chapter 4 done 2026-12-16: the reboot's Act I plays to its end** (`story_reboot_ch4.py`, walked from Chapter 3's end
  save through Harlan, Gym 4, the blackout, the vault and the morning to END OF ACT I, V101 2 / V102 5, `ACT1_FROM=ch4`;
  both halves of the split walked; side: #18, the Field Medic). Chain save `rb_act1_end.rxdata`.
- [x] **Acts II–III with every battle fought** (Reuben, 2026-12-18: "get to it!"): `RB_REAL=1 ACT1_FROM=act2`, four
  full playthroughs, `design/ACTS23_DIFFICULTY.md`. Found and fixed: the AI could not attack Wonder Guard (Base Fixes
  011); 208 named trainers never saw the player (`mapgen/build.py`, 79 maps; this was the level jump at each chapter's
  first boss); the Snowy Mountain roads' ordinary trainers won half their fights (softened on 12-18 and restored on
  12-19: "please do not nerf fights"); the blackout fee emptied the wallet (Core 054: the
  engine's fee or 10% of the money carried, 5% on Casual, Hard unchanged). Wardens and story bosses untouched.
- [x] **One fought run from New Game to the ending, every fix in** (2026-12-19, run R: 1,356 battles):
  `design/ACTS45_DIFFICULTY.md`; Act I's own numbers are a section of `design/ACT1_DIFFICULTY.md`. Money never at $0.
- [x] **Acts IV–V walked and fought** (2026-12-19): legs rb24–rb31 (`050_RebootActs45.rb`). The first walk ended in
  the Act IV Game Over on its own ordinary picks (the warning added for it was taken out on 12-19: no warnings before
  a game over; chapter saves instead, Core 056). An action door only answered when stood on (Core 055, ten
  doors). Five old scenes moved the reboot's chapter or started the old Festival: retired, and
  `tools/audit/reboot_moves.py` is a check. The Wyrmspine's and the Rift's road trainers won 16–80% against the
  typical team (left so: the v81 road versions were removed on 12-19). 15 late rival teams had no Mega: done (`run_mega` 93/93).
- [x] **Every door, stair and map exit checked** (Reuben, 2026-12-19): `design/DOORS.md`, `tools/audit/doors.py` (a
  check), `story_zzz_door_fixes.py` (44 maps).
- [x] The walker does not stop for Odessa's HM02 after Gym 8, so its flight from the Rimed Sands to Wyrmrest
  (Chapter 18 → 19) is done by hand and logged FORCED. Have rb19 take the gift. **Done 2026-12-20:** rb19 steps off
  the Pit door before the hop to 270 and takes HM02 ("in the Bag"); the walk from rb21 to rb31 logged "RESULT FLY to
  map 460" and ended "0 problem(s)". (That walk took the Ch10 Vault road, `RB_PICK="Stay in the Vault to stop Solis"`:
  always picking the first choice loses all eight Plates and earns the Ch16 Game Over GO_RB_CRUCIBLE_EARLY, as built.)
  Gym 11's crash in the walker is fixed too (080's push helper is `s_push`, no longer replacing 040's `g_push`).
- [x] Gym puzzle rooms 13–18 walked blind, no skip (`design/GYMS_13_18_BLIND.md`, `design/GYMS_BLIND_NOSKIP.md`, 2026-12-19).
- [x] The shared-gate hop 594 → 690 was blocked for the walker in the Acts II–III walk of 12-19 (it read my gate's
  way back as a road). The walker's map graph is corrected; walked again 2026-12-20 (rb20/rb21), no block.
- [ ] The model player has no held items and no TMs. A third kind of run that equips what the road hands out would
  sit between this floor and the win-rate test's typical team.
- [x] A blind playthrough of Act I (Reuben, 2026-12-16: "play thru it as if u had 0 knowledge"): `RB_BLIND=1` on the
  walker logs every line and objective and takes the player's screenshots. Fixed: the Main Quest and the chapter cards
  on reboot saves (Trials 142), the old Pageant (145) and Playhouse Juno retired, the badge-case chord and stage
  directions skipped, badge names and next-stop lines after Gyms 1–4, three off-screen scenes restaged (570, 578, 529).
  Gemini's part is in REVIEW.md (2026-12-16, "A blind playthrough"). Then Gemini's own blind-playtest report and its
  32 voiced filler lines went in, with the Ch1 wild-level ramp (Lacecliff 9–13, Marram Down 12–16).
- [x] The cut-over (Reuben, 2026-12-22: "new game needs to be on new story!"): New Game turns S195 on (`NEW_GAME` in
  Core 053). Saves already begun keep the old story, so its events stay in the map files. All 73 checks run on the new
  story now, and a New Game was walked in the real engine with nothing set by hand. **(Gemini)** the play build.
- [ ] Cap Lock's side quests still carry the old story's chapter numbers (`:chapter`). The gyms come in the same order, so
  the caps should be the same; check them against the new chapters.
- [x] Act I difficulty, every battle fought (Reuben, 2026-12-16): `RB_REAL=1` on the walker
  (`rb_ch1/020_RealBattles.rb`) and `RG1`–`RG4` in the win-rate test (`winrates_reboot.rb`). Results and changes:
  `design/ACT1_DIFFICULTY.md`. Done: the Exp. All from Larch, Reid's Lv 5 Ember off on Standard, the Saltmere road's
  trainer and wild ramp, Casual Tamsin and Marisol.
- [x] Standard Gyms 1–4 measure 0–3% (typical, at the cap and prepared). Reuben, 2026-12-16: "they are meant to be
  hard"; losing boss fights is intended. The Standard teams stay.
- [x] Difficulty for all five acts, every boss fight (Reuben, 2026-12-16): `design/DIFFICULTY_ALL_ACTS.md`. The level
  ramp (`tools/audit/level_ramp.py`: no jumps after the Chapter 1 fix), the EXP budget (`tools/audit/exp_budget.py`),
  79 fights' win rates (`tools/audit/boss_table.py`). Acts II–V's story fights are re-keyed to the caps in force
  (`WRB.rekey`), the Festival to its rule of 95. Changed: Casual Odessa, Ilsa, Bastian, Magnus, Nyx −2 levels; the
  Casual orchard Heracross (Attack ×0.55, HP ×0.8); Reid's first partner is a Lillipup; Chapter 1's road is a ramp.
- [x] **2026-12-20, later: every Casual boss team has its Standard team's count** (Reuben: "maintain consistency of 6 mons rather than nerfing the fight by taking out mons"). 152 Pokemon added back to 94 Casual teams (at the team's own Casual levels, level-up moves, its IVs, no EVs, no item); `tools/audit/casual_counts.py` in run_checks. Then `tools/content/tune_casual.py` lowered levels only, all six together, until each Warden's Casual rate was 85%+ over 60 fights; checked over 90: Gyms 1-18 83-100% (Rook, Corvin, Celestine and Anja 83), Zekrom 84. Level shifts: Tamsin, Marisol, Rook -3; Sahar, Brann, Celestine -4; Nyx -5; Sigrun -6; Odessa, Bastian -2; Anja -3; Ilsa, Ysolde, Magnus -1. Then the Mega check caught that the first retune had taken the Mega Ring and stone off Magnus, Nyx and Sigrun on Casual: both are back (Metagrossite, Absolite, Salamencite) so the Mega stays part of the fight in every mode; Magnus a further -3 for it (83% over 60), Nyx 83% and Sigrun 89% unchanged.
- [x] **2026-12-21, Standard and Hard swapped (Reuben: "can u swap the standard vs hard restrictions? put the random into standard ig"):** the random second-best pick (25%, within 85% of the best, never giving up a KO) is Standard's now; Hard takes the best every turn and keeps switch prediction. run_boss_ai's deterministic checks run on Hard and the second-best check on Standard (11/11). DIFFICULTY_ALL_ACTS.md says its Standard and Hard prepared columns predate the swap.
- [x] **2026-12-21, every Warden and story boss re-measured with the boss AI (Reuben: "yep go for it"):** `design/DIFFICULTY_ALL_ACTS.md` rewritten. 117 fights (the reboot's Act IV–V story fights and the Trio Keepers added), with a new Hard, prepared column. Standard and Hard cells are 30 fights each, Casual 15. Prepared Standard averages 58%, prepared Hard 43%. Against 2026-12-16: −2 points prepared, −1 typical, most cells inside the noise. The run found a crash: a double started with two trainers and no version numbers (Ch3's poachers, Ch17's barricade, Underveil, the Cragholm mine, two game-over fights) raised NoMethodError in Core 058's wrapper before the battle. Fixed, and guarded in run_break_guards. `tools/audit/boss_table.py` now prints the Hard column and the new keys. Open (in the doc): Casual under 82% (the hijacks, Marchetti Ch12, the Sun Court pair, Hollis and Magnus, Kael, K9, Valen); Hard measuring easier than Standard at the Gilded King and the Ruin Route Orin; trainers over the cap on six maps.
- [x] **2026-12-21, boss AI lookahead (Reuben: "yep go for it, good idea"):** Bosses 010. Before picking a move, a boss plays each option through against the foe's known moves: who acts first (priority, speed, Trick Room, field priority, the foe's own priority moves), whether it faints before acting (−40), a sure KO (+25), a two-hit race won (+10), stat boosts by threat (+15 when it survives two of the foe's best hits and can't KO now, −10 when it survives only one, −30 when it is KO'd anyway). A foe that is asleep or recharging can't hit back; one locked by a Choice item or Encore has only that move. run_boss_ai: 11 checks, including lookahead outcomes and set-up safety. Win rates against the harness's AI-piloted player (prepared, Gyms 6–17, 15 seeds × 3 starters): Standard 67% with it vs 69% without, Hard 37% vs 39%; Nyx dropped the most (Standard 73→58%, Hard 38→18%). Some single fights got much harder: the Gilded King alone 7/12 → 0/12 against six Lv 100 legendaries, Dorian's Encore now taking 4 tries. Tests adjusted, none of the game: ruin_route (RG6 8 attempts, RG7 anchored lead), run_mega (anchor keeps its HP through level-ups), Seven Bouts 8 runs, the beauty contest's host line after Gemini's rewording. `PRISM_LOOKAHEAD_OFF=1` on run_winrates turns only the lookahead off.
- [x] **2026-12-21, boss AI (Reuben: "build this ai upgrade"; "for hard ... at random, it picks the 2nd most optimal move"):** `plugins/Prismfall Bosses/010_Bosses_TrainerAI.rb`, for SkillLevel-100 foes on Standard and Hard. (1) Picks: the top-scoring move, a coin only between exact ties; Hard takes the next-best 25% of the time when it scores within 85% of the best and doesn't give up a KO. (2) Priority attacks when slower and KO'd this turn. (3) Replacements rated on speed and knockouts against the Pokémon in front. (4) Hard singles: switch prediction, 50% at the first danger spot, then (switches+1)/(spots+2) from what the player has done in that battle. Damage is the AI's own rough_damage with the fields hooked in, measured within 5% of the engine's real hit (9 cases incl. Dragon's Den, Hollow Cathedral, Volt Absorb, Levitate, Wonder Guard). `tools/harness/run_boss_ai.rb` in run_checks (9 checks). Win rates against the harness's AI-piloted player (prepared teams, Gyms 6–17, 15 seeds × 3 starters): Standard 69% with it vs 70% without, Hard 39% vs 40%, so no measurable change. Essentials' best skill already took its top move ~99% of turns, and the AI-piloted player switched out of only 3 of 81 danger spots, so prediction mostly helps against human players. Where it does show: Dorian's post-game Encore against six Lv 100s used to be won on the first try and now takes six (five losses first), and the Pit Ringer (Ch9) now takes five tries instead of three or fewer, mostly from the boss picking better replacements. Those flow tests get more tries (Encore 10, Pit Ringer 8), and the Hijack's Plates check runs 16 rounds instead of 8. `PRISM_BOSSAI_OFF=1` on run_winrates runs the same fights with the old AI.
- [x] **2026-12-21, counters (Reuben):** (1) the type rule (immune to a Warden's type on its own field and super effective on it; not obtainable in the two stretches before the gym) for Wardens 1–14 only ("until midway thru act 4... after that all bets are off"); Wardens 1–4 also have no gated answer before the gym at all (no Graveler before Rook); Shedinja the one exception, a Fernveil B-Rank reward from 10 badges. (2) Complete counters by moveset ("a gastrodon with storm drain completely counters [a Water/Electric-only Lanturn]"): `tools/harness/run_walls.rb` in run_checks, every Warden and story boss on Standard and Hard; 16 move swaps leave 0 walls beyond Shedinja (REVIEW 13). (3) Shedinja not exempt ("yes give it moves that hits shedinja"): 88 more one-move swaps from Ilsa on; the 9 that can learn no Fire/Flying/Rock/Ghost/Dark attack (Magnezone ×5, Ch14 Juno's Shiinotic and Lilligant) are listed, their teams answer it.
- [x] **2026-12-20, the reboot's story bosses on Casual** (Acts II–V, measured for the first time: 18 new cells in `tools/harness/winrates_reboot.rb` for Chapters 13–20, doubles as doubles, the finale's tag battle with Reid beside you). Before: Act IV–V bosses won 2–47% on Casual (Ilana Ch13 2, the tag battle 2, Orin 2, the Eighteen 12–33, the Trio Keepers 20–43). Full teams kept; eased only on Casual. Untrained stats first (IV 20 or the team's lower one, EV 0) on the Act IV–V teams, so the levels stay near the cap: 1–12 levels down (most 2–8; `tools/content/tune_casual.py`, now with a STORY table). Where that was not enough, Sitrus Berries for power items, Super Potions for Full Restores (Orin) and no stat-setup moves (a legal attack in their place): Ilana Ch13 and Ch20, Solis Ch20, Orin, Roman and Tessa Ch16. After, over 90 fights each: every one 82–100% (Kael 82; the tag battle, Tessa Ch10 and the Ruin Knowledge Keeper 83). Standard and Hard untouched, the finale included ("keep it hard!"). `casual_counts` now also covers Orin, the Eighteen and the Trio.
- [x] **2026-12-20, Casual retuned (reboot fights, 60-90 fights each):** Magnus 71 → 87%, Nyx 82 → 90%, Sigrun 42 → 86%, Kyogre 77 → 87%, Groudon 69 → 88%, Zekrom 81 → 88%. Casual only: no Full Restore for Magnus, Nyx and Sigrun (the Mega taken off here was put back, line above; Kommo-o is back too); the three legends' Casual stat multipliers lower. Standard and Hard untouched.
- [ ] Casual still under 82% (old story only): ~~Tamsin 73~~ (86% over 180 fights, 2026-12-18: the 73 was a 30-fight sample), Magnus 73, Nyx 73, Sigrun 53; Kyogre 77, Groudon 63,
  Zekrom 77; Festival K8 77, K9 60, Valen 67, Voss 40, the Gilded King 53, Quent 27. Sigrun's is the matchup, not her
  levels (−3 moved it 53 → 57). Retune the old story's bosses when the reboot's Acts II–V are built.
- [x] The reboot's Acts II–III walked in the engine (Reuben, 2026-12-17): `design/REBOOT_ACTS23_PLAYTEST.md`. Legs
  rb16–rb23 (`030_RebootActs23.rb`, `ACT1_FROM=act2`): Chapter 5 to END OF ACT III with no break, after the fixes
  (reboot Wardens for Gyms 5–12, four road doors, the Lumen–Mainline link, retired old cutscenes, the tableau player,
  field names, the ruin-route call). New audits: `tools/audit/reboot_leftovers.py`, `tools/audit/reboot_reach.py`.
- [x] The gym puzzles played and Acts I–III read blind (Reuben, 2026-12-18): `design/REBOOT_ACTS23_PLAYTEST.md`,
  "2026-12-18". Gyms 5–12 door to Warden on their proofs' routes (`040_GymPuzzles.rb`, `ACT1_GYM=n`); four gym doors
  and Fly were shut on old-story values (reboot doors, `story_reboot_roads.py`); side stories fenced to their maps
  (`:stay`); the road in each chapter's first objective; old cast copies retired; cast quest-givers wait for their
  quest (`Reboot.giver_waiting?`). New audit: `tools/audit/reboot_old_lines.py`.
- [x] The choices' other branches (2026-12-18): every option of every Acts II–III choice played in the engine
  (`RB_PICK`, `RB_THIRD`, `RB_NOSAVE`); nothing broke. Fixed on the way: the filter towers after the choice, the
  silent wall south of Lucent (a spoken gate until Act IV is built), a blackout inside a side story.
- [x] Pre-flight for Acts IV–V (2026-12-18): `design/REBOOT_ACTS45_PREFLIGHT.md`, `tools/audit/reboot_preflight.py`.
- [x] Acts II–III with every battle fought (`RB_REAL=1`): above.
- [x] The reboot's Acts IV–V: built by Gemini 2026-12-18, walked and fought 2026-12-19 (above).
- [ ] **Waiting on Gemini from the 12-19 critique** (`gemini_recommends/REVIEW.md`): Acts IV–V staged as Act I is
  (82 narration boxes, the Festival and the finale on one tile each, three endings with one epilogue); Crownhaven
  re-dressed for the reboot (36 old-story characters stand in it); (the Wyrmspine's field: withdrawn 12-19);trainers on the road into Gyms 13 and 16; the way from the Rimed Sands to the Pilgrim Pass; Giratina's
  question read by something; Harlan's, Astrid's, Maren's and Daro's faces; the `OCTAVE_SINGER` charset; twelve
  placeholder lines (nine doors, three Plate warnings).
- [x] The finale is three fights in a row five levels over the cap of 95 (Solis and Ilana 98–100, Orin six at 100,
  Arceus 100). Reuben, 2026-12-20: "keep it hard!" Left as built.
- [ ] Waiting on Gemini: Juno's pre-battle lines, the 741 → 742 road (or Odessa's line), the Mainline plaza's south
  side, old flavour live on reboot saves. From 12-18: a spoken line from Skyreach to Lucent, Odessa's news said
  twice, the two `:stay_line` placeholders, the Wardens' second-visit lines, Ironreach's townsfolk for Chapter 8,
  the 106 lines of `reboot_old_lines.py`, the bond quests' `:chapter` values (now live).
- [x] The retired pools and caps in `run_winrates.rb` (G1–G3, K1, J1: cap 15/19/23) describe the game before 12-14. **Done 2026-12-21:** the default run is the reboot's RG1–RG4; the old cells are marked old-story (kept until the cut-over).
- [ ] Interlude loadouts 7–10 (wait for the characters' art and classes).
- [ ] Acts II–V build sheets, after Act I is walked.

## 0. From the reboot review (2026-12-09, `gemini_recommends/CLAUDE_REVIEW_2026-12-09_reboot.md`)

The review of `bcd5f75a..e3741299` found the game still playing the old story after the first hour, seven red checks,
and layers, specs and built maps out of step. Section letters are the review's.

- [x] **(Reuben 2026-12-14 19:42)** Acts end on a multiple of 5 (40, 55, 70, 85, 90); Mentor Tove on every Kaito Proving Dojo floor trains the party up to the last finished act's cap after the side quest Open Mats (`SQ_OPEN_MATS`). `design/LEVEL_CURVE.md`; SPINE Revision 29. Gemini: REVIEW.md "2026-12-14, late" (her lines and sprite).
- [x] **(Reuben 2026-12-14 23:21: go ahead)** The Pell Playhouse auditorium trainers to 19–22 and Juno's Gala partner team to 38–40 (`design/LEVEL_CURVE.md` "Two stragglers"); base Essentials' Flame Burst AI crash in doubles fixed (`~Prismfall Base Fixes/010`, checked in `regressions.rb`).
- [x] **(Reuben 2026-12-14 18:14/18:50)** Level caps redone (first pass: acts opening on multiples of 5, superseded at 19:42). Gemini: REVIEW.md "2026-12-14, night".
- [x] **(Reuben)** A4: Brann's locked fight lost its Mega in `758ee4d0`. Reuben 2026-12-14: "restore it". Already back: `0c9a7be3` (12-10) restored the Mega Ring and Cameruptite on Standard and Hard; `run_mega` fights his Mega Camerupt.
- [ ] **(Reuben)** B3: port the reboot into the staged Chapters 3 to 16 as a change list, or restage from the thinner reboot scripts. Reuben 2026-12-14: "fix it". Porting into the built chapters: the change list is `design/REBOOT_PORT.md`; the scripts now carry the game's chapter and gym numbers (files keep their names). Staged 2026-12-14: Ch6 "Off Camera" + "Sanitation Order" (608), the Ch9 pre-vote hallway (263), Voss's Ch12 broadcast hijack (746); each plays through in the engine (`visual/flow`). Not staged: the Sluiceworks run (584 is off the Reedholms). **(Claude)** still: walk Ch6 from a chain save; the reboot's lore lines inside shared scenes.
- [x] **(Reuben)** D: should one loss to Kestrel in twenty chapters lock the golden ending? Reuben 2026-12-14: "yes it should". It already does (117: any lost or fled bout K1–K7, any difficulty, sets `pf_kestrel_lost_bout`; K8 doesn't count); `run_kestrel_k5` now checks it.
- [ ] B7: pillars 1 and 8 against the Hard and Ruin work.
- [x] **(Gemini)** A2: `mapgen/layouts/crownhaven_finale.py:509`, the Arceus outcome check (verified fixed at line 510: `[1, 4].include?($game_variables[1])`).
- [x] **(Gemini)** A6: K5 party restore (verified fixed via explicit `in_past_party` flag in `117_Boss_KestrelK5Memory.rb`).
- [x] **(Gemini)** A7 to A9: verified resolved (`story_ch18..20.py` use V139/V140/V141 step pages with zero duplicate actors; `story_sidequests_reboot.py` patches in-place via `storylayer` preserving story events like `708 Juno (Bride Tree)`).
- [ ] **(Gemini)** A5 data side: Celestine's stone and Z-crystal, Kestrel v50's Mega, Valen's Zygarde set, the Ruin v1 Zygarde.
- [x] A1: Ironreach (map 274, `CH9_STEP` 5) fought Kaito's Lv 17 to 20 Gym 1 team. Gone 2026-12-14: Kaito is Gym 8 at Ironreach again (Revision 27), his Lv 56-59 teams; his rookies are an optional spar at the Proving Ring (111).
- [ ] **(Gemini)** Revision 27 hand-offs (`gemini_recommends/REVIEW.md`, "2026-12-14, evening"): ~~the four story gifts still early (Eevee "Understudy", the attic Sinistea, Frigibax "Sledge", the stowaway Tandemaus)~~ (Claude 2026-12-15: promised, they arrive with their line's seal; `design/LEVEL_CURVE.md`), ~~Act I and II wild levels under the cap band~~ (0 left), Act I and II wild levels under the cap band (413 validator warnings), lines and rumours to voice, layouts to carry the layers' edits.
- [x] A3 (undone 2026-12-14, Revision 27: Dorian's seal is first): gate the road out of Ferrow's Landing on Kaito's seal. Done 2026-12-09: `mapgen/layouts/story_gym1_gate.py` (520, the Accord barrier and guard), walked in the engine (`GO_KEYS=check_gym1_gate`).
- [x] A5 test side: the Nyx inverse-chart check in `run_story_hooks.rb`; re-run every suite and regenerate the reports. Done 2026-12-09: `bash tools/run_checks.sh` writes `docs/CHECKS_REPORT.md` from the run (quote it, never type a pass count).
- [x] **Lost again, restored 2026-12-10 (after merging `0c9a7be3`):** four game overs had no WARNING box, against Reuben's rule (a WARNING before every trap that is not a joke). Sweet Tooth (220), Pull the Nail (265) and Loyal (708) lost theirs, and the played consequence before the card, when the specs were regenerated on 2026-12-07; Looking Back (743) lost its WARNING in `0c9a7be3`. `story_gameovers.py` could not put them back because it stopped at map 440, whose vendor Gemini had rewritten. The layer runs again; the four are back, rebuilt, and played in the engine (each: one WARNING before it, ledger entry, reload).
- [ ] **(Gemini)** The cause is still there: a layout that regenerates a spec drops whatever a story layer put on it, and nothing fails. Run `bash tools/check_build_sync.sh` before a push that regenerates specs; it lists what a re-run of the layers would change. After today's restore it reports 5 built maps that differ from a fresh build of their spec (420 422 424 590 611) and three specs where a layer would now delete lines you wrote: the TM lines of the Warden events on 293 and 313, and Juno's scene at the Bride Tree on 708 (a layer would replace it with `pf_trial_talk`). I have not touched those; do not run `tools/rerun_story_layers.sh` blind until they are sorted.
- [x] Maps 440 and 487: your merged vendor and audience events have their own sound, flash, WARNING and checkpoint, so `story_gameovers.py` no longer puts `pfm_go_moths` / `pfm_go_chains` or a second WARNING in front of those two cards. The helpers are still in `mapgen/ruby/031_GameOvers.rb`.
- [x] `tools/harness/visual/gameovers/010_GameOverClips.rb`: the Sweet Tooth clip typed an event id (42) that became 44 when the noodle-supper events were added to 220; it reads the id by name now.
- [x] A10: the pier crowd on map 100. Done 2026-12-10: their three lines could never be read (the docking autorun walks them through the gate before the player can move, and they are gone after the scan), so the lines are said in the docking cutscene now and the NPC pages are empty (`story_early.py` DOCKING; spec 100 patched by hand to the same content, because the spec belongs to `wave10_towns_craft.py`). Build: 0 warnings; walked in the engine (New Game to badge 2, 708 s). The `MAP_AUDIO` entry for map 111 is done.
- [x] E1: port the reboot's teams into `tools/trainer_gen/gen.py`, or retire the generator. Retired 2026-12-09: it refuses to run without `--pre-reboot`; `pbs/trainers.txt` is the source.
- [ ] E2: `bash tools/check_build_sync.sh` to "IN SYNC" (both agents, before every push).
- [ ] D: raise the first two routes or add a dojo ladder to Gym 1 (Gemini designs, Claude wires).
- [x] Walk from a new game under the 12-04 rule. **2026-12-15 (Reuben: "do the thing!"): New Game to the end of what is built (Ch17 stretch B), one chain, every walker from the save the one before wrote** (`tools/harness/visual/run_chain.sh`; logs in `/home/claude/prismfall_chain/logs`). Act I 2965 s (47 battles, 4 badges); Ch6 21 min, Ch7 16, Ch8 14, Ch9 27, Ch10 22, Ch11 36, Ch12 19, Ch13 15, Ch14 28, Ch15 10 (resumed at Gym 14 by its own save), Ch16 16, Ch17 9. Found and fixed on the way: the Ch9 Conclave softlock (the arch blocked until K4, the gym open; cb93ae9d); `pf_chapter_card` keywords through Gemini's Story CG wrapper (022); the Act I walker still on Kaito's Gym 1; Ch15's walker ringing 392's twin bell; Ch17's walker without `auto_advance` for Nyx's scene. The new Ch6/Ch9/Ch12 reboot scenes all played in the walk.

Added 2026-12-09 evening, from the full list (`gemini_recommends/2026-12-09_claude-reboot-review/OBSERVATIONS.md`, 98
entries; the numbers below are that file's):

- [x] **(Gemini)** 2.4: verified resolved (`454` has only `Warden Celestine Aubade`, `474` has only `Warden Sigrun Ashfall` — no duplicate Story Checkpoint clones).
- [x] **(Gemini)** 5.6: verified resolved (`036_DynamicTitle.rb` uses read-only `Marshal.load` cached by `[path, mtime, size]`, never rewrites save files).
- [ ] **(Gemini)** 7.1: ~~map 340 has three unreachable events and 64 cut-off tiles~~ (fixed 2026-12-16: `Observatory Apprentice` → `[26, 36]`, `Warden Kaito (Marrowgate Reveal)` → `[40, 30]`, rebuilt cleanly). 4.13: Volcarona at Lv 29 in Gossamer Wood and twelve more under-levelled evolutions (`pbs/encounters.txt`).
- [x] **(Gemini)** 8.1: `design/WALKTHROUGH.md` header updated 2026-12-16 with honest `2026-12-08` pre-Rev-2.1 snapshot scope noting staged vs scripted beats. 6.12: commit messages clearly attributed.
- [ ] 5.3: a real-engine run of K5 on both routes (the suite never starts a battle); parked 2026-12-09, Gemini is still changing K5. ~~7.2: the doubled event on 928~~ (done 2026-12-10: `story_ch15.py` gives the pavilion's own `Anja (cage)` event its pages instead of adding `Anja (taken)` on the same tile).
- [x] 3.12: the map checker's `TRIAL_<id>` assumption. Fixed 2026-12-09, and it found six quest givers that raised `No TALK entry` when spoken to (240 x2, 247, 248, 300, 306); removed, and skipped in `story_sidequests_reboot.py`.
- [x] **(Gemini)** 11.6: `[GLACIER_SCOUT,Sten]` in the Ch20 script against `[HARPOONER,Sten]` in the PBS (fixed to `[HARPOONER,Sten]`). 11.5: `check_duplicate_cast.py` (`0` doubles).

Added 2026-12-09 night, the Prism Arena rework (`gemini_recommends/2026-12-09_claude-kestrel-fight-feel-and-prism-arena/PROPOSAL.md`, Part 3):

- [x] The arena answers the trainers: flare, ascend, chord (`136_Field_PrismArena.rb`; `run_prism_arena.rb` 29 of 29; Valen's Final run in the engine). Arceus and Voss keep the timed order.
- [x] **(Gemini)** A ring HUD from `FieldEffects.prism_ring(battle)`, and a flare and an ascension animation (`013_Bridge_PrismArenaHUD.rb` live).
- [x] Measured 2026-12-10 (`run_winrates.rb`, the new `PRISM_TIMED=1` runs the old timed tour; 30 fights a cell, typical and prepared teams, Standard and Hard): the knockout-driven arena and the timed tour give the same results within noise for K8, K9, J4, Valen and the Gilded King (BALANCE.md section 7 has the table). The rework did not move difficulty, so no team was changed. Valen's party order still reads as a lead order only.
- [x] (2026-12-16: re-keyed by `WRB.rekey`, re-measured in `design/DIFFICULTY_ALL_ACTS.md`; the pools are still the old story's.) `tools/harness/winrates_r4.rb` still gives the challenger the level caps of 2026-11-26 (K8 94, J4 90, Valen 96); the teams have risen since the Kaizo overhaul and the reboot (aces 98, 96, 100), so its absolute numbers understate the player (Valen: 0 wins in 30 for the prepared team). The comparison above is unaffected. Bring the cells' caps and pools up to the reboot, then re-measure BALANCE.md section 9 as a whole; until then its tables describe the old game.

Added 2026-12-10, Reuben: "the eclipse arena just seems like a weird hybrid between the colosseum arena and the starlight arena" and "make sure all the move animations are correctly wired" (`gemini_recommends/2026-12-10_claude-eclipse-rework-and-move-anims/NOTES.md`):

- [x] **Eclipse Finalis reworked** (`148_Field_EclipseFinalis.rb`): a five-round clock (Penumbra 2, Totality 2, Diamond Ring 1), Syzygy (attacker, move and target of one type: super effective), second types swallowed and unblockable slicing moves in Totality, a flare that burns every stat change and a round of critical hits. No flat multipliers. `run_eclipse_finalis.rb` 66 of 66; twelve rounds in the engine against Kestrel's six (`battlecheck`, `BC_ONLY=eclipse`), no exception.
- [x] Kestrel on it: his Gauntlet boosts ride through the flare (`ward_from_flare!` in `117_Boss_KestrelK5Memory.rb`; nothing else of Gemini's roster changed). Measured on Gemini's v8 against the first version and no field: `design/TRAINER_FIELD_PLAYBOOK.md` §12.
- [x] (closed by Reuben 2026-12-10 night: balanced as it is) **Phase 3 of Kestrel's gauntlet is much easier on the reworked field** (a fresh AI team beats v8's two-pip Morwen 30, 30 and 28 times of 30, losing one to three Pokémon; on the first field she won 15, 30 and 2). The flat boosts that made her a wall are gone on purpose. Lever on her side (a third pip, +2 Mega surge), for **Gemini and Reuben**. Phase 2: still no test team wins; 1.7 / 1.3 / 1.0 of his six Megas fall, against 1.2 / 0.5 / 1.0 before.
- [x] **(Gemini)** Live Black Sun / Eclipse Finalis Battle HUD + Corona/Toll VFX & SEs (`plugins/Prismfall EBDX Bridge/018_Bridge_EclipseHUD.rb`, `PF_Eclipse_Toll.ogg`, `PF_Eclipse_Blind.ogg`; `ISeq` + live Ruby unit test PASS; five-pip clock withdrawn per NOTES.md §1).
- [x] **(Gemini)** `gemini_brain/references/research_log.md`, `decisions_log.md`, and `docs/RC_PLAYTEST_REPORT.md` 115 all updated to describe the reworked 5-round Eclipse Clock.
- [x] **Move animations.** 27 moves played Tackle (no `[FAIRY]` section and no Normal `statusMove` in `animationmap.txt`) and 30 status moves played an unrelated generic. `016_Bridge_MoveAnimWiring.rb`: 161 moves borrow the animation of the move they look like, Fairy and Normal get type defaults, 15 missing sound names get stand-ins. `tools/audit_move_anims.py` writes `docs/MOVE_ANIMATIONS.md` (650 own, 161 borrowed, 43 generic, 0 Tackle, 0 silent). Engine tour of all 872 moves, 1,076 animations, none raised, fell back or left a sprite out of place: `docs/MOVE_ANIMATIONS_TOUR.md`.
- [x] **(Gemini)** ~~Grassy Terrain borrows Ingrain~~ (fixed by Claude); all seven stand-in sounds synthesized & registered in `audio/manifest.tsv` (`Anim/Flash`, `Anim/Flash3`, `Anim/Heal4`, `Anim/Ice7`, `Drop_Heavy`, `clap`, `Explosion1`, 44.1 kHz Stereo Ogg q6 `<= -2.5 dBTP`).
- [x] **Codex republished 2026-12-10** (version `1796931938-6f15`, built from the tree after `5679280c`): all 28 sources Gemini changed since the last publish read first. Five small contradictions noted for Gemini in the notes (§4).
- [x] ~~**The two base projects have different move data.**~~ Fixed 2026-12-10 evening (next block). The headless suites run on option B of `docs/SETUP.md` (Gen 9 Pack 3.2.5), the playable copy is option A (3.3.8). On B the seventeen pre-Gen-9 slicing moves have no `Slicing` flag (Sharpness does nothing for Gallade's Night Slash, Psycho Cut, Leaf Blade, Sacred Sword there), and 94 moves differ in PP, 11 in power, 2 in accuracy. Every headless win rate was measured on B's numbers. Either move the test copy to A's PBS, or add the flags in `~Prismfall Base Fixes`. The Eclipse field names its blades by list, so it is the same on both.

Added 2026-12-09 night, more fields (Reuben: take them from Reborn, Rejuvenation and Desolation):

- [x] **Starlight Arena** (`:STARLIGHT`, `141_Field_Starlight.rb`, after Reborn's): the summits at night (726, 746, 886, 929 through the new `night:` key in `design/FIELD_DEFAULTS.yaml`). `run_starlight.rb` 31 of 31; a battle on it runs in the engine on the bridge's fallback room.
- [x] (done by Gemini, `0c9a7be3` / `f7b18bc3`; battles on all seven run in the engine with them, 0 exceptions) Its backdrop `field_starlight` and a bridge profile (brief in `design/FIELD_BACKDROPS_NEEDED.md`); a cloud layer over the stars while weather is up would show the rule.
- [x] **Chess Board** (`:CHESS_BOARD`, `142_Field_ChessBoard.rb`, after Reborn's and Desolation's): the Court of Wardens (486) and the Throne Room (487). Pieces by party slot and best stat; the player is told theirs at the start. `run_chess_board.rb` 34 of 34.
- [x] **Deep Earth** (`:DEEP_EARTH`, `143_Field_DeepEarth.rb`, after Rejuvenation's): the Lightless Deep's floor (845) and the Wyrmscar Rift (864). Gravity all battle, doubled weight; the move Gravity halves every foe's remaining HP (bosses hold). `run_deep_earth.rb` 26 of 26.
- [x] (done by Gemini, `0c9a7be3`, with a piece HUD) Backdrops `field_chess_board` and `field_deep_earth` and bridge profiles (briefs in `design/FIELD_BACKDROPS_NEEDED.md`); a piece glyph by each name bar on the board (`FieldEffects::Chess.piece(battle, battler)`).
- [x] The Wardguard's ladder rung is fought on the Chess Board now (`030_Ceremony_Ladder.rb`) and Aldous's team was rebuilt for it: his lead is the Pawn, his last the Queen, and on Hard Escavalier is the King with a King's Rock. He was the only battle in the Court; the Throne Room (487) has none.
- [x] **Back Alley** and **City** (`144_Field_BackAlley.rb`, `145_Field_City.rb`, after Rejuvenation's pair; each turns into the other): alley on the Long Drop (672) and the Lowlight (181); city on the Smokestack Parade (811) and Lower Crownhaven (480, 496, 497). `run_streets.rb` 30 of 30.
- [x] **Glitch** (`146_Field_Glitch.rb`, after Reborn's): the Meridian Black Site (699). Category by type, one Special stat, the old type chart. `run_glitch.rb` 18 of 18.
- [x] **Mirror Arena** (`147_Field_MirrorArena.rb`, after Reborn's): the Mirror Mere (742), the Hall of Mirrors (348), the Speculum (346). It shatters into the Inverse field. `run_mirror_arena.rb` 22 of 22.
- [x] **Measured and tuned 2026-12-10** (`tools/harness/measure_field_trainers.rb`, `docs/field_trainers_test/RATES.md`): six level-matched Pokemon against each of the 17, old team on the old field and new team on the new one, two challenger teams, 30 battles a cell. The first sets made the Rift pair a wall on Standard (57 losses in 60, from 12); Baxcalibur's Icicle Crash on Deep Earth was most of it (a crashing move, x1.5, that Gravity also makes unable to miss). Standard and Casual now show the field's rules without stacking them; Hard keeps the heavy version. Nothing else was changed.
- [x] **The trainers on the seven new fields** (Reuben, 2026-12-09: "make sure the trainers are also updated for the fields"): 17 trainers, `tools/trainer_field_sets.py` (teams; re-runnable; edits `pbs/trainers.txt`), `mapgen/layouts/story_new_fields.py` (the Rift's and the Summit's events set their own field; second teams for Lowell, Ondine and the Riders; two new trainers on the Black Site so the Glitch field has a battle), `design/TRAINER_FIELD_PLAYBOOK.md` section 11, `run_field_trainers.rb` 183 of 183.
- [x] (done by Gemini, `0c9a7be3` / `f7b18bc3`) Backdrops and bridge profiles for `field_back_alley`, `field_city`, `field_glitch`, `field_mirror_arena` (briefs in `design/FIELD_BACKDROPS_NEEDED.md`).
- [x] **(Gemini)** The two Black Site researchers (Halloway, Fuse; map 699, south atrium) rewritten in `mapgen/layouts/story_new_fields.py` `RESEARCHERS` (2026-12-16); all 11 field-changed maps audited (`340 Mirror-Arch Portal Sign`, `346 Speculum South Sign`, and `346 Mirror Tactician` updated from stale `INVERSE` to live `:MIRROR_ARENA`; maps `340`, `346`, `699` rebuilt).
- [x] **(Gemini)** `story/39_SCRIPT_CH20.md` line 124 (`[GLACIER_SCOUT,Sten]` → `[HARPOONER,Sten]`, verified `check_script_trainers.py`: `0 missing from pbs/trainers.txt`).
- [ ] **(Reuben)** Two results of the measurement are left as they are until you say otherwise. On **Hard** the Rift pair (Hjal & Ama, Deep Earth, with Icicle Crash) beats six level-matched Pokemon 59 times in 60; it was 19 in 60. The Wardguard's ladder rung on **Casual** went from 3 losses in 60 to 19 (the Chess Board's Pawn and Queen, not his moves). Both are one table edit in `tools/trainer_field_sets.py`.
- [x] Opening key-events GIFs, 2026-12-10: `docs/cutscene_previews/ch00_key_events.gif` (the last ferry, the queue at the gate, the scan), `ch01` (the starter, Juno's spar, Kestrel, the orchard and the Bleed, Kaito's seal), `ch02` (Saltmere, J1, the Playhouse, Dorian, the Eevee). From one walk, New Game to badge 2 in 716 s, with `ACT1_SHOTS=1 ACT1_HOUR=16` (the walk records the opening's beats now, and can pin the game clock so outdoor frames are not night-shaded by the hour the capture runs at). Chapter 3 waits on the story-route call.
- [ ] Back Alley has only route trainers on it. (2026-12-22: the Quorum's and the Pavilion's fights use the Chess Board, Glitch and City now.)
- [ ] The shortlist taken from Reborn, Rejuvenation and Desolation is finished (seven fields). Of those games' fields, `design/FIELD_RESEARCH.md` section 4 now has only Frozen Dimensional and Infernal with no Prismfall counterpart; several others are folded into an existing field rather than standing alone (Big Top and Concert Venue in Grand Stage, Short-Circuit in Neon Grid, Haunted and Holy in Hollow Cathedral, Murkwater and Swamp in Corrosive Mire, Sky in Stormfront). Say if any should become its own field.
- [x] `011_FieldEffects_MapDefaults.rb` is generated: Juno's J0 no-field entries had been typed into it by hand and a regeneration would have dropped them. They are in `design/FIELD_DEFAULTS.yaml` now (`exceptions.trainers`).

---

## 1. Maps
- [ ] **Pass 2 (Claude refines Claude's own maps):** every row in `mapgen/REFINE_QUEUE.md`. Tap Chamber 255 done 2026-11-26 (the crisis staged, actors leave on self switches, every branch and the lose path checked in the engine: `tools/harness/visual/ch8/007_TapCapture.rb`; its Ch8 neighbours 244/249 have their story layer, `mapgen/layouts/story_ch8.py`). Still open: the stage-direction pass: bracketed narration becomes move routes, emotes and screen effects (`design/MAPGEN.md`).
- [ ] **(Gemini) Pass 3:** after pass 2, Gemini refines each map in that queue.
- [ ] **(Gemini) Fixes in Gemini-owned layouts** (Wednesday audit): A11 Marram Down 528 (stairs, Headbutt trees), plus the routes_craft, saltmere, lumen and briarwick fixes in Parts A–J.
- [ ] A9 Thistledown Manor 546 and A10 Pageant Hall 145 (Claude-built; Wednesday audit).
- [x] `mapgen/build.py`: a post-paint BFS reachability check (2026-11-27, `mapgen/reach.py`, REACH warnings; also `python3 -I mapgen/reach.py [ids]` on maps_out without a build). Every warp, door and action event must be reachable from the map's arrivals (every built map's transfers, literal scripted transfers / movetos, swaps seeded from the source map's fill, HealingSpot / fly spots, joined edges, `walk_from`); the fill is a superset of any story state (an event counts as whichever page lets you through; Surf, bridges and ledges modelled; puzzle rooms add their model's cells). `--strict` fails only on "exact" maps (no puzzle room, unparsed relocation, Through / jump player route or tile write). First run on HEAD (217 maps): exact misses on **145** Pageant Hall (16 events: the wings and the side boxes are cut off), **244** Hearthguild Hall (the Cider Cask is walled in on all four sides), **249** Slag Ward (3 Door plates in two cut-off pockets); approximate (puzzle rooms): 154 (5 fans / boxes), 546 (Armchair g2). Owners to fix; a spec's `reach_ignore: [regex]` exempts deliberate scenery. Once the g7 proofs pass, `--strict` stops on these.
- [x] `mapgen/build.py`: gate packaging on `export_tilesets_rxdata.py --check` (2026-11-27, `tools/package.sh`: before anything is touched; a stale Tilesets file stops packaging and keeps the last dist/; tested both ways in a hermetic /tmp copy, 04cfadf0).
- [x] `mapgen/build.py`: warn when an action-button event sits on a walk-on tile it can only be faced from the side of (2026-11-27, `mapgen/reach.py` STANDON: Game_Event#over_trigger?, so only check_event_trigger_here runs it; flags pages that show a tile or a Through charset on a passable tile; it catches the old 252 cracked mould). First run: 100 (6 quay lamps, 3 Through pier NPCs), 132 (4 rope ladders: the Lofts model uses them from beside), 522 / 525 (the sleeping Glassed bugs, Through), 524 (silk seam, silk wall, fallen log: also walkable), 546 (attic hatch), 568 (34 frozen gusts). Owners to fix. **132 and 546 fixed** (2026-11-27, b737bcfa): the Lofts rope ladders and the dropped attic ladder are stood on (Player Touch, a spec note each; puzzles/loomhouse.py uses the ladders from their own cell); 546's wedged Armchair g2 is `reach_ignore` scenery; reach.py 132 546: 0 REACH, 0 STANDON.

## 2. Bosses and battle engine
- [x] **No-legendary-captures safety net** (Gemini Part B.2): Core `027_LegendaryGate.rb` (`Prismfall.legendary_catch_allowed?` / `story_legendary_locked?`; Legendary / Mythical / UB / Paradox flags + Type: Null, Silvally, Kubfu, Urshifu) deflects every wild ball before S160 (Bosses 004 `pbThrowPokeBall`); `:LOYAL_THREE` registered (Bosses 112: three `:catch => false` bosses + `Prismfall::Bosses.loyal_three`, PARTNER_OGRE if `:ch10_ogre == :ogre`). `PARTNER_OGRE` ("Gossamer Ogre", Ogerpon Lv 48) in PBS; harnessed (winrates_r4 cells L3O/L3M/L3F/L3OA/L3FA: Standard 53–98%, Hard prepared 90–100%). 2026-11-23. Still to do: Hard's "second Pokémon at its side" when alone.
- [x] **Gym 1 Dorian redesign** (Gemini Part C; Reuben's locked Meloetta ace): gen.py + PBS (v0/100/200, and the Pageant Bout v90 Kecleon → Lv 90 Meloetta), Grand Stage `:not_moves => [:RELICSONG]`, Bosses `111_Boss_DorianMatinee.rb` (0.80/0.85/0.78), native Smeargle Sketch rule in `validate_trainers.py`, C.6 story/design text. G1 harness: Casual 93–100%, Standard 42 / 62 / 75% (sparse / good / full), Hard realistic 2–5% after tuning (BALANCE.md §9). 2026-11-23.
- [x] **EBDX sprite fixes** (Gemini Part A.3): Bridge `011_Bridge_SpriteFixes.rb` (FrontShiny/BackShiny → "Front shiny"/"Back shiny" fallback, .PNG retry, scale 1 for single-frame statics ≥160 px with no SpriteScale, 22 Gen 6–9 floaters in `PrismfallEBDX::FLOATING`); `tools/normalize_png_ext.py` (117 renamed in the local engine; run it on `pf_engine_run` too). Real-engine smoke: Juno intro battle OK. 2026-11-23.
- [ ] **-> Gemini (REFINE_QUEUE hand-off, 2026-12-06 late).** **EBDX sprite work, rest** (Gemini Part A.4–A.5): stale single-frame files in `Graphics/EBDX/Battlers/Front` (172_1, 483_1, 999: Gemini's engine; ours has none), (the animated-strip importer landed from Gemini in c000368).
- [x] **Missing multi-bar bosses registered** (2026-11-25; Groudon, Giratina, Pecharunt, Wyrmrest Reshiram and the Loyal Three came earlier): Bosses `113_Boss_ValenZygarde.rb` (Ch21 the Final: trainer boss on Valen's Zygarde, v0 / 100 / 200; bars 2 / 2 / 3, Complete Forme on the last bar, Power Construct held until then), `114_Boss_VossSilvally.rb` (Ch21 the Hijack: Voss's or Quent's Silvally, 3 bars; Memory / form / type follow the arena; `:ch21_reach_kestrel` asked in battle when bar 2 breaks if `KESTREL_FALLEN`; bar-3 regeneration on `:let_go`; `VOSS_FEIGNED`), `115_Boss_GiratinaOriginTrial.rb` (Ruin R1: Origin Forme on `:INVERSE`, bars 2 / 3 / 4, ends when the player holds back a round once armed, `:catch => false`). `tools/harness/run_finale_bosses.rb` 63/63; win rates in BALANCE.md §9 ("Finale bosses"). Left: Hard's Loyal Three partner; the R1 graves map and event; the Ruin Valen (v1) has no bars.
- [x] **Arceus `:gym_order` rotation and the `:prism_turn` bug** (2026-11-25): Bosses 005 `prism_state` now returns the arena's live Hash (the frozen summary had no `:turn`, so no break ever turned the Plates, and `:prism_interval` raised FrozenError); `:PRISM_ARENA` `:set_order` / `:gym_order` (Field Effects 136, `borrow_pool` override in 004); Bosses 103: bars by story variant (Bound 6, Gilded 6, Miscalibrated 5, War 7, Judgment 7), bar k cycles the gym fields of gyms 3k−2..3k, forced locks, HARMONY_BUFF, the seventh bar. `Prismfall::Festival::Draw` (the scripts' name) now resolves (Core 015). Casual Arceus eased (it was 0% in the harness); Standard / Hard untouched.
- [x] **Arceus, rest** (2026-11-26; the "best field" skip, the Casual telegraph and the `:bossboost` ruling done 2026-11-27, see the battle-systems status below): Gilded's last bar refills 3× at the Casual bar HP, then the Gilded Chain (result `:gilded_chain`); Judgment's Giratina-Origin partner (`PARTNER_GIRATINA,Depths` Lv 100 in PBS; Bosses `:partner`, a 2v1) and every lock forced; the Wardens' lines between bars (Core 033 `kneel_bar` with 11's stage directions and the lock outcome; Bosses `116_Boss_ArceusLocks.rb`: the forced-lock beat at each break, the unasked War / Judgment bars); Standard's 2 Recovers a bar (`:move_limits`). Casual's Gilded refills halved. `run_finale_bosses.rb` 87/87, `run_story_hooks.rb` 0 failed; ARCG / ARCJ in BALANCE §9b. Still open: §7's "best field" skip, the 2-turn Casual telegraph, `:bossboost` HP; Reuben to rule on Standard / Hard Arceus (0% for the harness) and Hard Valen.
- [x] **Arceus and Valen retuned so a prepared team can win** (2026-11-26; Reuben: "use best judgement"; BALANCE §9b "Retune"): Arceus bar HP ×0.32 / offence ×0.8 / defences ×1.0 on Standard and Hard, per-variant bar HP, defences-only forced locks on War / Judgment, Gilded's four-piece last bar with carry-over; Valen's Complete bar at 0.6 / 0.5 of its HP, Hard bars ×0.7, no +1 Defense a break. Prepared (60 a cell): Standard 28–40% on every Arceus variant and Valen, Hard 10–22% (Judgment 5–13%); Standard typical ≤ 10%; Casual unchanged or up.
- [x] **Refusals and Voss** (2026-11-26, second pass; BALANCE §9b): a refusing Warden's lock raises its Plate's one stat (+1) on Standard / Hard instead of every stat; "one Warden in three refuses" 0% → 18% Standard / 8% Hard prepared (120 a cell). Voss's NULL resets every stat stage at a break (its Swords Dance / Flame Charge snowballed): Voss 13% → 28% / 12% → 23%, conduit live 10% → 29% / 10% → 17%; Quent unchanged (37–45% / 18–22%). Casual and typical unchanged. `run_finale_bosses.rb` 93/93.
- [x] **Tag battles: one Mega per trainer** (2026-11-25): `PrismfallMega::LIMIT = :trainer` (the per-side rule stays as a switch); a registered partner keeps its Mega Ring (`pbRegisterPartner` → `$PokemonGlobal.partner[4]`, handed to the ally; only the ring). `run_mega.rb` section 5: both foes of a pair, a four-trainer tag battle (four Megas, one a trainer), a ring-less partner. 78/79: the one failure is PBS data (Directorate raid trainers Grane / Ostrander / Vell and Rook v16 match the "important fight" pattern without a Mega), not the engine.
- [x] **Mega lore for one Mega per trainer** (2026-11-26): "One heart to a ring ... Two rings across the floor means two hearts coming at you" and "Glass is jealous, though, where hearts aren't" (Bastian, Trials 114 + story/07_ACT_IV.md + TRIALS_QUESTS.md), MEGA_EVOLUTION.md §1.1 / 3.2 / 4 / 6 / 6.3, the Ch21 tag note, BALANCE, Z_MOVES, EEVEE_OCTAVE, WALKTHROUGH. Left: SPINE.md Rev 20 / 23 still says "one of each per side" (Reuben's directive; his call); `run_mega.rb`'s trainers.txt rule (Directorate raid trainers, Rook v16); the Redeemed Kestrel partner team (v93–95) holds no stone, so Morwen's Ring can't Mega in the tag battle.
- [x] Groudon `:GROUDON_UNDERSANDS` balance at cap 67 with 13 badges (first capture: Precipice Blades after bar 1 swept a Lv 66 party; the capture had 12 badges, so some of the party disobeyed). Harness it like Kyogre.
- [x] Kyogre `:KYOGRE_ISENMAR` balance at cap 55 (`design/BALANCE.md` §9d; AI parties at Lv 54–55 lose).

## 3. Teams and hooks
- [x] Ch15 engine hooks (2026-11-25): `pf_echo_follow` (`mapgen/ruby/013_EchoFollow.rb`: `:convoy` / `:stop` / `:off?` / `:arrived?`, and the crypt's `:record` / `:replay` / `:clear` / `:echo_at?`, V370; saved in `pfm`); K6's one-turn `:BLEED` overload (Field Effects `013_FieldEffects_StoryHooks.rb`, on his 4th Pokémon, back to the Cathedral and its stage after one full turn); the Hush's mute (`mapgen/ruby/014_Hush.rb`: no BGM/BGS/SE/ME on 808, step ripples, `pfm_hush_lift` at the far edge). `CE-1` is the cutscene agent's `:CH15_GLASSFALL` (alias `:CE1`). **Still needs maps/art:** the Steamline's lane (a terrain tag or tile list for `lane:`), sledge events and the steam-thinning overlay; Gym 14's crypt events; map 808 and a ripple animation (`HUSH_RIPPLE_ANIMATION`, the dust puff stands in).
- [x] Pattern across the Ch14–16 key-event captures: Groudon, Giratina and Zekrom each swept a cap-level AI-played party after their first bar. Check whether the post-break buffs stack too hard for bosses, or whether the demo AI just never switches. Run the Kyogre-style harness on all three. **Ruling 2026-11-24 (Reuben): hard on purpose; only Casual is eased.** The 11-23 rebuild was reverted; Standard / Hard are the original designs, Casual has ×0.5–0.6 offence and no setup move (82–100%). Harness cells BKYO/BGRO/BGIR/BZEK; BALANCE.md §9.
- [x] Balance-check Giratina `:GIRATINA_DEPTHS` at cap 71 with 14 badges. In the first capture, after bar 1 the INVERSE field's "The Reverse World answers the wild Giratina's call!" fired every turn, and a Lv 70 party never reached the Origin bar. Check that hook vs bosses.
- [x] Partner teams: Redeemed Kestrel (Ch21) is `[RIVAL_KESTREL,Kestrel,93]` / `94` / `95` (`Prismfall::Rival.partner_version(9)`; version 21 is K2). 2026-11-25.
- [x] Ch21 staging, engine side (2026-11-25): Core `033_Finale.rb` (`Finale.hijacker`, `pf_finale_hand` with GO_HIS_HAND / Concord Dawn, V117 mirror, `Finale.lamps` + `Finale.montage` + `pf_finale_montage`, `pf_finale_tag_battle` (partner + the two v21 foes), the 18 release / 18 refusal lines spoken on the boss's `:prismfall_arceus_locks` with V118 and `Finale.lock_state`, `Finale.vignettes(id)` / `pf_vignette?` and the Last Shatter slides); Cutscenes `019_Scenes_Finale.rb` (Larch's code-drawn 11-lamp board, a live-map letterbox, `pfm_cutscene` hook points `:HJ_RINGS` / `:HJ_CRADLE` / `:HJ_LOCKS` / `:HJ_CROWN` / `:HJ_DESCENT` / `:CH21_BLEED_SKY` / `:CH21_VALEN_LIGHT`); `mapgen/ruby/018_Crownhaven.rb` (`pf_pylon_lock` / `_release` / `_refuse` / `_force`, `pf_pylons_sync`, `pf_warden_kneel`); Valen's crystal stage (`:prismfall_valen_crystal`, kept for the Coronation). **Still needs maps/art:** the Prism Arena (491) with events named as 018's header lists (Pylon 1–18, Stand n, Cradle, Crown, Arena ring n, Descent n, Ring floor, the Wardens); kneel charsets (`kneel_NAME`, `kneel_PLAYER`); the crystal overlay sprite (EBDX Bridge listener); per-beat montage shots (`:MONTAGE_<ID>`; a 2-second hold on the map until then); the ending vignettes' autoruns on the reused maps; the epilogue slides.
- [ ] Ch20: **engine side done 2026-11-25**: the Grounds Ladder driver (`Prismfall::GroundsLadder.challenge(:KEY)` per pavilion, `.run` in sequence; Core `030_Ceremony_Ladder.rb`), Valen playable (Interlude loadout 5: his team without Zygarde, walk only, menu shut), the procession (`Ceremony.procession` data with the Rook / Corvin / Magnus / Pip variants; `pf_ceremony_step(gym)` / `pf_ceremony_procession` / `pf_pylon_light` / `pf_ring_light` in `mapgen/ruby/018_Crownhaven.rb`), the white vision (`pf_ceremony_vision` / `_end`), the consent banners (`pf_banner_white?(gym)` / `pf_banner_read(gym)`, kingdom colours before Day 1), Kestrel's K8 tear-off (Field Effects 013: at the first Plates turn the arena goes still). **Not built:** the Crownhaven maps and their events (the arena stair and Ring, the banner row, the pavilions), the Night of Masques stage.
- [ ] Ch19: **PBS done 2026-11-25** (Sigrun and Marisol partner v19 to the script; `ISENMAR_TRENCHER`, `ISENMAR_HIRDMAN`, `ASHKAAR_SOLDIER` Garrok/Senna, `ASHKAAR_EMBER_RIDER`, the mixed pair; the Toll guard `[ASHKAAR_OFFICER,Orrin]`; `[THORNWATCH,Brome]`). Still open: re-wire maps 920–926 (war.py calls the Rev 18 Soldier/Captain blocks and stages the partner double on 926); WAR-1's `legends: false` variant (the Wardens' aces); the badge-case 18-tone chord; the Skaldfast great-hall interior.
- [ ] **-> Gemini (REFINE_QUEUE hand-off, 2026-12-06 late).** Ch18: (`THORNGUARD` and `[THORNGUARD,Captain Rowe]` done 2026-11-25); the Ogerpon follower (S223, never in the party); Gloaming's permanent-dusk tone and the lantern-moth market.
- [ ] Ch17: (PBS and types done 2026-11-25: `SUMP_BARON` Mother Gutter partner v17 + ledger fight, `GILDER_AUTOMATON` the Terrace Warden, `[MERIDIAN_DIRECTORATE,Mallory]` / `Kade`); the Sun Court glow sequence (18 lamps, a PC glow overlay). (Rook's Ch16 partner `[LEADER_ROOK,Rook,16]` is done.)
- [x] **The Interlude party/charset swap (shared helper, all five Interludes):** Core `028_Interludes.rb`. `pf_interlude_start(n)` / `pf_interlude_end` / `pf_interlude?(n)` / `pf_interlude_heal` / `pf_interlude_title(n)`; loadouts I–V in `Prismfall::Interlude::LOADOUTS` (I and III load Kestrel's K2+2 / K5 PBS teams, II Rowan, IV Wenlow, V Valen without Zygarde); stash in `Prismfall.state.custom[:interlude]` (save-safe), V119 set/cleared, loadout Pokémon purged from party and boxes on end. Interlude builders: use this, don't write another. 2026-11-25.
- [ ] **PRIORITY (Reuben, 2026-12-07 01:28): the battle system. Gemini is revamping the whole story (the world read as generic fantasy, not Pokémon), so Chapter 17 staging is parked at CH17_STEP 5 (`story_ch17.py`, saves `ch17_mid_independence`, `ch17_mid_bargain`) until the new scripts land.** Done so far: every headless suite re-run (run_all 0 errors, mega 79/79, finale bosses 98/98, Trials 263/263, war legends, weather cells, story hooks, trainers 0 errors); a real-engine check of twelve battle kinds with EBDX, 0 exceptions (`tools/harness/visual/battlecheck/010_BattleCheck.rb`); found and fixed: four Wardens without a Mega in the Lv 100 Gauntlet; running away counted as a win on 491 (post-game Arceus) and 181 (junction boxes), and a win counted as nothing on 703 (Old Pincer) (`story_battle_fixes.py`, `tools/check_wild_gates.py`); two stale tests. The player's own actions too, with the scene's four menus answered from a script (same file, the `p_*` battles): a catch (outcome 4), running (3), a Hyper Potion from the bag, switches, the player's Mega, the player's Z-move through the "Unleash its Z-Power?" box, a ball at a trainer's Pokémon (blocked), where balls are disabled (refused), at two wild Pokémon (refused), running from a boss (refused): 21 battles in all, 0 exceptions, every outcome as expected. **Not covered by any of this:** EBDX's menu windows themselves (the bag, fight and party screens are answered, not clicked), and how battles LOOK. **Next:** mid-battle barks still missing (K4, Kaito, the tag battle's Cave turn, J3, Ilsa's field line needs a field-change hook), boss break and bar display, the 60 validator warnings (Casual / Hard variants that fall back).
- [x] **Done from the order of work below, night of 2026-12-06 / 07** (Reuben confirmed the Rejuvenation removal: "nope thats intended"): (1) the Rejuvenation clean-up, code and documents (bfb1d46c, 4f6db082; S182 / S184 / S185 retired). (2, part) Gemini's proposals: `map_audio_zero_warnings` (44 entries, 0 warnings), `drip_nadir_loop_fix` (3 BGS, measured), `sprint3b` §5 (the four registry errors and ten flag warnings: `check_map_events` is at 0 errors, 0 warnings; It Keeps the Rain In wired on 743 with the Hatenna, Mother Gutter's Ledger a real card on 423, `123_Quests_Late.rb` / `157_Talk_Late.rb`, Trials test 263/263), `go_liars_pyre_vfx` Part 1 and the three other game-over pictures (wired, re-recorded, reel republished), 434's flags. (Bug) the Iron Pit Arch on 260 was open before Kaito: four blockers now, played in the engine. **Still open from (2):** `qa4_trainer_card_and_battle_ui`, `cast_voices_expansion`, `credits_and_ebdx_cleanup`, `403_foremen_patrols`, `sprint3b` §1 (223 roof terrace for Ch7's Ward Night) and §4 (17 sprites), `sprint4_art_maps_sfx` (`V2_OWNED` 596, the Zainab stand-in), `cutscene_canon_restaging`, the still-water tag in `rcompose.py`, and the 12-05 five. **Two quests wait on map work asked of Gemini in REVIEW.md:** The Twilight Cloister (seven chapels on or beside 440) and Nine Hundred and Ninety-Nine (a coin trail and a chest). **Next: Chapter 17** (434 The Ledger is built; Gemini walled 425's side alleys; props and the Sun Court lamps are in `graphics/`).
- [ ] **ORDER OF WORK, Claude (triage of 2026-12-06 late; Reuben: hand Gemini what suits Gemini, start on the rest).** (1) Rejuvenation clean-up on my side (`gemini_recommends/2026-12-06_rejuv_asset_compliance`): the three cameo trainers, `NA_VENAM` / `IS_ALEXANDRA`, portraits, VS themes, the ch7 / ch10 / ch11 hooks, then the docs. (2) Gemini's proposals that need my hands, none answered in REVIEW.md yet: `qa4_trainer_card_and_battle_ui`, `map_audio_zero_warnings`, `drip_nadir_loop_fix`, `cast_voices_expansion`, `credits_and_ebdx_cleanup`, `403_foremen_patrols`, `sprint3b_m5_a3_and_flags`, `sprint4_art_maps_sfx`, `cutscene_canon_restaging`, and from 12-05: `story-rooms-v2-visual-pass` (retire my builders for 983 / 953-956), `p0-tileset-invisible-walls-and-reach-fixes` (the pier NPCs on 100), `froslass-yokai-and-dex-lore-quests`, `cameos-v5-true-b2w2-overhaul`. (3) Wire Gemini's Ch16 pictures and cot sheets. (4) Chapter 17 (`story_ch17.py`, walk from `ch16_end`). (5) Live Wire and His Hand. (6) Re-walks owed: Ch15 and Ch9 on Gemini's re-dressed maps, the one-sitting runs. (7) Narration boxes in my layers. (8) Systems: Slivers, Trading Chain, Mystery Egg, badge-tier overlays. Handed to Gemini: the "-> Gemini" lines below and `mapgen/REFINE_QUEUE.md` "HAND-OFF".
- [x] **The main folder is current again (2026-12-06 night; Reuben: "ur call, just make sure no work is lost").** Everything that was uncommitted in `/home/claude/fangame` is kept three ways: the branch `wip/main-folder-uncommitted-2026-12-06` on GitHub (389 files, one commit on top of 98d45c0e), `/home/claude/prismfall_wip_backup/2026-12-06_main_checkout/` (the full patch, a tarball of every modified and untracked file, the old `flood_surge` folder), and `git stash` (the five bridge-transition files). Only those five files and the untracked `flood_surge` folder were set aside (Gemini's versions are in the tree now); the other uncommitted files (battle captures, playtest and backdrop tools, CREDITS, REQUESTS, town map positions) are still in the working folder, untouched. The second checkout `merge_wt` is gone. Work in `/home/claude/fangame` as before.
- [ ] **Game overs, the six-pillar review (Reuben 2026-12-06, Gemini's proposal: repurpose, keep all 25).** 23 canonical + 2. **Done 2026-12-06:** `pf_warn` before the last choice of every non-joke one on a map; chains rebuilt: The Throne, Into the Line, Liar's Pyre, Let Them Listen, Willing, Pull the Nail, Loyal, Overtime; the consequence played before the card on every map game over (`story_gameovers.py`: `restage_fatal`, `before_card`; `mapgen/ruby/031_GameOvers.rb` with Gemini's `pf_go_*` sheets); 016_Staging: a game over clears the held-black flag (Load last save came back black). All recorded except His Hand. **Left:** GO_LIVE_WIRE (its prompt is inside the battle: needs a WARNING there and the discharge played) and GO_HIS_HAND (Core 033, with Ch21); Stay Out could use Gemini's Crownhaven pan when 480 has a spire lamp; the narration boxes in my layers (story_early.py first). Clip harness notes: a clip that loads a chain save after Loyal's crashes in the follower factory (order them first); `ch6_end` was saved mid-scene and cannot start a clip. Ch17 note: the barricade trigger row on 425 can be walked round by the side alleys; the Ch17 layer needs a zone across the tier.
- [ ] **Gemini hand-offs not wired yet (2026-12-06 night):** the Ch16 pictures `pf_c16_blueprint` / `_footage` / `_screen` (030_Cogsworth.rb draws its own), `pf_go_glass_frost`, the Interlude IV cot sheets (`pf_sweetrot_cot`, `pf_wenlow_bed`), the Sliver at 811 (56,3); proposals to review: `2026-12-06_cutscene_canon_restaging`, `2026-12-06_credits_and_ebdx_cleanup`. Done: 811's Weezing "Clear Air" (`CH16_CLEAR_AIR`).
- [x] **Ch16 re-walked a second time, 2026-12-06 night, on Gemini's Grand Map v2 rooms** (c0a52007: 404 / 405 / 406 / 407 / 409 redressed) and with the 811 Weezing in: one sitting from `ch15_end`, 0 -> 10, 782 s, 10 battles, same party; log `prismfall_chain/ch16_rewalk_v2rooms_demo.log`.
- [x] **Ch16 re-walked on the merged maps, 2026-12-06 evening** (after Gemini's narration waves 2-3 and the runtime sweep, 091d06bb): one sitting from `ch15_end`, CH16_STEP 0 -> 10, STORY_CHAPTER 17, 784 s, 10 battles, same party; `ch16_mid_gym` / `ch16_mid_vault` / `ch16_end` rewritten; log `prismfall_chain/ch16_rewalk_merged_demo.log`. Ch15 (390 / 393 / 805 / 806 changed by Gemini) is NOT re-walked yet.
- [x] **Ch16 chain done 2026-12-06** (`story_ch16.py`, rooms 404 / 405 / 406 / 407 / 409 first pass, `030_Cogsworth.rb`; walk `ch16/010_Ch16StoryCapture.rb`, saves `ch16_mid_gym`, `ch16_mid_vault`, `ch16_end` on Midstair with STORY_CHAPTER 17). **Left:** the `:expose` branch (Sallow's dock, the arrest), the 363 aftermath and a lost officer fight are written and not walked; 403's foremen do not patrol; Weezing "Clear Air" waits on a chimney-top (811); the five Slivers and the optional quests (`ZE_LETTERS_DOWN`, `NA_LIFT_STRIKE` closing at S146) are not wired; Rook's and Magnus's / Sallow's hangouts; a GO_OVERTIME clip.
- [ ] Ch16 engine pieces: **done 2026-11-25**: Wenlow's interlude (loadout 4 of Core `028_Interludes.rb`: `WENLOW` charset, Amoonguss / Swalot / Gastrodon Lv 62) and the `GO_OVERTIME` prompts (Core `029_TimedPrompts.rb`: `pf_overtime` runs the whole countdown, `pf_overtime_prompt(n)` one prompt, `pf_timed_choice` for anything else; 3 s, a draining bar, a timeout is Go). **Left:** the night-shift foreman patrols on 403; maps 220/223/406 and Officers Grane / Tull in PBS.
- [x] Ogerpon into Juno's J4 team when `OGERPON_TRUSTED` (a load hook). 2026-11-27: Core `034_JunoOgerpon.rb` (`:on_trainer_load`, like `PrismfallMega.morwen_ring_swap`): RIVAL_JUNO 40-42 / 140-142 / 240-242 only; Ogerpon (Teal Mask, Defiant) takes Lilligant's slot, item, IVs and EVs (Hard: 252 Atk / Spe, Swords Dance), Lv +1 (Casual +0). Boot probe (all three difficulties, with / without the key / `:hesitate`, J3 / J5 / J7 untouched, a real `Rival.battle`) all pass; `run_story_hooks.rb` +2 checks, 0 failed. Nothing is given to the player.
- [x] Aurelia 824–826 `:WATER_SURFACE` overrides for Amaria and Titania. 2026-11-27: `design/FIELD_DEFAULTS.yaml` `exceptions.trainers` (FESTIVAL_AMARIA / FESTIVAL_TITANIA v1 / 101 / 201, either one first) -> Field Effects 011 regenerated (`tools/field_defaults_to_rb.rb`). Probe: the double on 824 / 825 / 826 x 3 difficulties x both orders is on WATER_SURFACE (18/18), Amaria v2 keeps the map's CAVE. Note for the map builder: diving still outranks trainer exceptions (FIELDS.md), so stage the fight where the PC has surfaced (825 / 826), or set the field in the event.
- [x] Ruin Route Inverse overlays: Nyx, Celestine, Aurelius. 2026-11-27, Field Effects `013_FieldEffects_StoryHooks.rb` section 4 (alias-chained, no core file edited): an Inverse overlay (the Inverse Field's chart on top of any field, never a double flip on `:INVERSE`; damage, immunities and the AI) for Ruin Gym 16 Nyx v1 (`:NEW_MOON`) and the Hijack's Aurelius v0 (`:PRISM_ARENA`, under every Plates turn), plus `setBattleRule("inverse")` for events; Ruin Gym 17 Celestine v1: down to her last Pokemon she says "Once upon a time, which was the only time." and `:FAIRY_TALE` becomes `:INVERSE` (a field change, as story/12 says). `run_story_hooks.rb` +9 checks (oracle = the plain chart inverted; main-game Nyx v0 untouched), 0 failed; `run_all.rb` probes / checks identical to HEAD.
- [x] **Gilded King rename + rework** (Gemini 2026-11-23, Path B "Aurelius", ids and art renamed THEODRIC → GILDED_AURELIUS / AURELIUS on 2026-11-24): text across story/design/tools, `[GILDED_AURELIUS,Aurelius]` with the treasury nicknames and new LoseText, Festival display "Gilded King Aurelius", the R3 / R6 / R7 scenes (`story/42_SCRIPT_RUIN_KING.md`), mid-battle barks (Z-Power 006), and the wiring: VS_IDS + THEMES (AURELIUS gold; TEO, WICK, ROWAN, MORWEN, DASK, VENAM), Portrait CAST (AURELIUS, VENAM, COLL) and the charset alias guard. 2026-11-23. Open: `mapgen/REQUESTS.md:1118` still says Theodric (another agent's uncommitted file); Reuben's BGM pick (Cosmic Air / Zoltraak / #133).
- [x] Ch11 harpooners at Lv 48–52. Checked 2026-11-27: already done in routes.py (3a13b75f, "Map 712 The Whalebone Road": `[ISENMAR_SOLDIER_M,Harpooner]` Drednaw 48 / Huntail 49 / Simipour 50 / Lapras 51 and `[ISENMAR_SOLDIER_F,Harpooner]` Arctovish 48 ... Empoleon 51; Hard 49–51, Casual 47–50), and `pbs/trainers.txt` matches `gen.py`'s output block for block, so nothing to splice; `validate_trainers.py` 0 errors, `coverage.py` 900/900. Not Ch19's Soldier blocks (79–82). For the map builder: story/30 puts the war-bound harpooners on 720 (the Sled-Road, after the court); routes.py has them on 712 with the skald (Rocker Bragi) and the war-sled sailor (Orm). Place the events on whichever map the chapter stager uses; the levels fit both.

## 4. Wednesday master audit
- [ ] Work through Parts A–J in order (P0 → P1 → P2), skipping what `gemini_recommends/REVIEW.md` marks done and the Gemini-owned layouts (section 1). Part D (staged transitions) belongs to the transitions agent. The economy follows REVIEW.md: a stone/evo clerk, seeds in Marts and an EXP Share, but Rare Candy past the cap only as a password.

## 5. Content density (`design/DENSITY_STANDARD.md`)
- [x] **Wave 0, the Ch5 rescue** (2026-11-23): the 3 softlocks (Valen at the Veil sets CH5_STEP 10; 608's service door leads back into the vault from step 11; `pfm_cutscene(:SH1)` is real: Cutscenes `016_Movies.rb` plays the Mourner's acting sheets and `Movies/pf_ch5_spire_shatter(_safe).ogv`); the 5 Gala/Lift trainers (Juno partner v13, Thistle v1, Pallbearer v5, Bereaved v5/v6) and the 6 Circuit Gym trainers (routes.py); the Glide Cycles Bicycle (`pfm_has?(:GALAINVITATION)`). Real-engine check: `tools/harness/visual/ch5/009_Ch5VaultCapture.rb` (Shatter → step 9, 608 door → vault, Larch → step 12).
- [ ] **-> Gemini (REFINE_QUEUE hand-off, 2026-12-06 late).** **Wave 0, rest:** Lumen Fly point. *(Interlude I "Lamplight" is built 2026-11-26: Larch at 3 a.m. on 952 → the hand-over on 182 → 106/105 as Kestrel → END OF ACT I / II — IMPRINTS, CH5_STEP 12 → 13, back at the Lumen Center; `mapgen/layouts/story_interlude1.py`, real-engine check `tools/harness/visual/ch5/010_LamplightCapture.rb`.)* *(Done 2026-11-25: the Lock Road trainers are in PBS, 30 across 580, 592, 590, 581, 595, 594, 593 and 584; their maps are unbuilt, so they have no events yet.)*
- [ ] **Wave 1 systems:** Glassfall Slivers (100, counter and exchange), the 6-step Trading Chain, the Mystery Egg (Ch3), and `encounters_badgetiers.txt` overlays for Badges 5–9.
- [x] **Retrofit Ch6–13, trainers** (2026-11-25): 25–34 route, gym and dungeon trainers per chapter in `routes.py` and PBS (3 versions each); counts per stretch are in `design/TRAINER_COVERAGE.md`. PBS only: none of those maps is built, so every one still needs its event.
- [ ] **Retrofit Ch6–13, rest:** ≥3 EventMons, hangouts and Slivers per chapter.
- [x] **Trainer species coverage** (Reuben's rule, 2026-11-25): every non-legendary species (900) is on a generic trainer at a plausible level; `python3 -I tools/trainer_gen/coverage.py` checks it and rewrites `design/TRAINER_COVERAGE.md`. Re-run it after any trainer edit. Regional forms: 54 / 54 on generic trainers (2026-11-26; Zen Mode is a battle form and comes from Galarian Darmanitan's ability).
- [x] **Ch14–18 route, gym and dungeon trainers from the scripts' rosters** (2026-11-26): 94 in `routes.py` and PBS, 3 versions each (Ch14 22, Ch15 17, Ch16 18, Ch17 16, Ch18 21, Gym 17's eight princesses included; Thornguard Ilsabet is on `THORNGUARD`, the Night Foremen on `FOREMAN`). PBS only: none of those maps is built.
- [ ] **Build from each new script's "Density" section, rest:** Ch19's roster (two of 14 are in: Isolde, Hjal & Ama) and Gym 18's six; EventMons and hangouts for Ch14 onward.

## 5b. Post-game build (`story/41_SCRIPT_POSTGAME.md`)
- [ ] **Done 2026-11-25:** the `:POSTGAME` Trials category (`TRIALS[:POSTGAME]`, "The Registry") and the Registry board (Trials `013_Trials_Registry.rb`: `pf_registry_larch` plays P1 (S270, V143 = 1) and the black card (S269, V143 = 5), `pf_registry_board` lists Tier 1 first and the sealed tiers with what opens them; S271–S294 written on card completion, S279 at 4 Tier-1 clears + S268, S285 at 3 Tier-2 clears + S267; Hollow Spring / Concord Dawn get Tier 1 only, Ruin gets no Convergence). Tier 1 cards T1-1 … T1-8 are wired quests (`115_Quests_Postgame.rb`, givers in `154_Talk_Postgame.rb`, map events specced in `design/TRIAL_EVENTS.yaml`), 51 legends as bar bosses with `:catch => :last_bar` plus the Type: Null and Kubfu gifts (`134_EventMons_Postgame.rb`). Tier 2 / Tier 3 cards are designed stubs (shown "NOT YET" once their tier opens). Tests: `tools/harness/run_trials.rb` 202/202, `tools/harness/run_story_hooks.rb` section 7. **Left:** the maps and events for every card (the Spire lobby 493 first), PBS for the Encore troupe (`[LEADER_DORIAN,Dorian,91]`, optional) and Kaito's five pit rounds (Kaito v92 stands in), the Black Site security fights, Tier 2 / Tier 3 wiring, `tools/trials_docs.rb` regeneration; Hesper's lighthouse scene; the Zygarde memorial; the Gauntlet's empty pedestals (`Prismfall::Finale.pedestal_line(gym)` has the lines); the Concord Zero sub-basement.

## 6. Cutscenes, audio and Codex
- [x] Cutscene P0 engine fixes from the cinematics spec §2.0 (2026-11-23): `hitstop` / `slowmo(0)` on the wall clock (no more deadlock), `bgm_cut` / `bgs_cut` and BGS memorize/restore, captions clear the letterbox bars; selftest 159/159 (the no-art portrait checks now use Delphine / Kassan: Martin and Wenna have art). Plus `016_Movies.rb` (play_movie, acting sheets).
- [ ] Cutscene P0, rest (Wednesday audit wording): bust lifecycle, input lock, fade/tint stacking. The two-pillar laws are the style rule. Rewriting existing scenes needs Reuben's sign-off, one scene at a time.
- [x] **In-engine cutscene engine installed, no `.ogv`** (2026-11-25, Gemini `2026-11-24_rejuv-advanced-animations-engine` §5): Cutscenes `017_AdvancedAnimations.rb` (engine + 13 scenes, newest versions) and `016_Movies.rb` (the `pfm_cutscene` registry with map guards, aliases, `SCENE_BGM` / `SCENE_SE`); session restore, interactive `say`, photosensitive damping. Ch5's Shatter on 952 is wired (`pfm_cutscene(:SH1)`, text fallback). Verdicts in `gemini_recommends/REVIEW.md`.
- [ ] Cutscene scenes waiting on maps (each is a logged no-op until restaged on its real map, then set `:staged` = `:canon` in `016_Movies.rb` `SCENES`): Ch8 → 244 (and split 240 / 255 / 244), Ch9 → 264, Ch10 → 708, Ch11 → 309, Ch13: none (the beats are staged by map events, `story_ch13.py`; `:CH13_FAULT` stays unwired: one scene per beat), Ch15 → 391, Ch16 → 223 + 363, Ch17 → 826, Ch21 → 491, Ruin R7 → 491 (split at the Kneel choice).
- [ ] Cutscene wiring left for the map owners: `pfm_cutscene(:CH2_PAGEANT)` in 145's pageant event (ready, plays on the built map); 926 keeps the four-outcome `Cutscene.play(:WAR_CLIMAX)` unless Gemini's single-outcome `:WAR1` is given branches.
- [ ] **Reuben decides:** Ch5 Lowlight cutaway in the vault scene (`SH1_LOWLIGHT_CUTAWAY`, off: the script keeps Dex for 608); the Gilded King's entrance theme (`ruin_cosmic_air` is provisional). Missing assets: `Pictures/cut_ch2_pageant_tear_90deg`, a bronze bell SE (`Foundry Bell`).
- [x] Audio v4.3 wiring (2026-11-25): `design/MAP_AUDIO.yaml` → `mapgen/map_audio.py` → `Prismfall Maps/013_MapAudio.rb` (117 maps, run-time, installed files only); trainer-type BGMs (all but the Gilded King, on hold); ME/SE hooks in `Prismfall Core/031_AudioCues.rb`; `VoiceTicker` (`Prismfall Cutscenes/014_Portraits_Voice.rb`, Options > Voice Blips); the 90-cue `AUDIO` matrix; v5 field-audio BGS. State and gaps: `design/AUDIO.md` §4b.
- [ ] **-> Gemini (REFINE_QUEUE hand-off, 2026-12-06 late).** Audio follow-ups: Festival ruleset music and ending themes (AUDIO.md §5.C3–C4; `008_Festival_Data.rb` / `018_Endings.rb`); `tools/package.sh` does not ship `Audio/` (run `audio/install_audio.py <game>`); no staged file for `Victory - Sovereign` / `Victory - Festival` / `Festival - Highlights`, the bespoke `Battle - Warden <Name>` themes, `Blade Pierce` / `Mask Crack` / `Bell Break`; `Drip - Nadir` v5 drops ~12 dB at its loop point (REVIEW.md); confirm the v5 BGS source licences, then update `docs/CREDITS.md`.
- [ ] **-> Gemini (REFINE_QUEUE hand-off, 2026-12-06 late).** Anime OST pool (`gemini_recommends/2026-11-23_anime-ost-situational-bgm`): Reuben auditions and locks, then the audio agent masters and slots the locked picks. Gemini needs to commit the audition page first.
- [x] **(Gemini)** `:CH17_NYX_SAKUGA` (`04ed1a29`, 025_SakugaCombatEngine.rb) has no trigger: write its beat into `story/36_SCRIPT_CH17.md` (suggested: first entry to the Warden Arena 433, before Nyx's battle) plus a Nyx pre-battle nod. Then **(Claude)** stages it behind a switch in the Ch17 layer and sets `:canon`. Review: `gemini_recommends/REVIEW.md`, 2026-12-12. **Done in v12 / staged by Claude 2026-12-13 (`story_sakuga.py`, `run_sakuga.rb`).**
- [ ] **(Gemini)** `tools/audio/compose_kestrel_v9_ost.py` still writes the deleted Echoes / Last Stand tracks (mark superseded); `story/39` line 394 still describes the v9 still plates; peak-check the stacked SE beats in 017.
- [x] **(Gemini)** `1cefc2ff` review (`gemini_recommends/REVIEW.md`, 2026-12-13): B1 the four sakuga scenes load `Graphics/EBDX/Battlers/Front/<dex>.png`, which isn't in the repo (engine: `Errno::ENOENT`, scene aborts at 3.6 s); B2 `pf_play_movie` is undefined, so the dojo demo never plays; B3 Ilsa vs Sigrun and Valen Ch5 contradict the chapter scripts; D1-D3 dojo reuses Gym 1 (Map 111), hides events by ID and can stick in dojo mode; A1 SFX at -4 to -16 LUFS with peaks up to +1.9 dBTP. **Done in v12 / staged by Claude 2026-12-13 (`story_sakuga.py`, `run_sakuga.rb`).**
- [ ] **(Reuben)** Kaito Dojo Exp Surge Drill: unlimited free Blissey/Audino at cap-2 from Badge 1. Keep, limit per badge, or reduce yield?
- [ ] **(Gemini)** Sprite review (`gemini_recommends/2026-12-13_claude-sprite-review/README.md`): redraw Young and Overdrive Kestrel; replace the shared 2 px stretch idle on all 93 trainer strips; rim-light the dark cast; bring the imported cameos, Juno's portraits and Celestine into the house style.
- [x] **(Claude)** Asset-resolution test for 025 scene assets; stage the dojo envoys as real events if Gemini agrees; wire the four sakuga beats once they're in the chapter scripts. **Done in v12 / staged by Claude 2026-12-13 (`story_sakuga.py`, `run_sakuga.rb`).**
- [x] **(Claude)** Reconcile story layers with the committed specs. **Done 2026-12-13:** three layers replaced events by delete-and-append (event IDs shifted on 20 maps; the sidequest layer wiped 708's story Juno); now in place, no anchors, stable on a second run; `rerun_story_layers.sh` reports content vs format changes. Details in REVIEW.md.
- [ ] **(Gemini)** v12 review (`gemini_recommends/REVIEW.md`, 2026-12-13): SFX loudness tiers instead of a flat -18 LUFS; real body poses in the `pf_pose_*` sheets; one contact exchange per sakuga scene; the redrawn overworlds' darker palette and style split; say whether story/36's new Nyx greeting replaces the live one and where Kaito's dojo nod goes; the `017:1341` double-dispose.
- [ ] **(Claude)** Ilsa's PBS team has no Gardevoir, but the Ch13 script and the sakuga give her a Mega Gardevoir. Align only with Reuben's OK (her gym is balanced).
- [ ] **(Gemini)** v13 review (`gemini_recommends/REVIEW.md`, 2026-12-13): `Battle - Kestrel.ogg` fades out at 237-245 s with no loop tags (cut on a bar or tag a loop); `:CH09_ROWAN_UNMASKING_SAKUGA` → a no-dialogue shot-4 insert on 264 (IR-1 is already live there); `:CH11_KYOGRE_HARBOR_SAKUGA` → map 300 with Anja and Juno, no Valen or Marisol, ending into the fight; restore `trainer_LEADER_SIGRUN`'s gym outfit; Kaito's skin from his battle sprite; mark each of the 12 trial scripts "voice pass" or "rework" (all 12 quests are already live) and drop the `[name: System]` boxes. (Manifest duplicate that hid the new Kestrel ogg: fixed by Claude.)
- [x] **(Gemini)** v14 review (`gemini_recommends/REVIEW.md`, 2026-12-13): the Kestrel and Marisol eye polishes didn't land (committed sheets = pre-v13); loop Unbound (and K1-K4) past the intro/fade with `LOOPSTART`/`LOOPLENGTH`; bring the five NB3 overworlds to ~24-32 colours and add a rim light for Nyx and Sable; Sigrun's leader sheet is still a copy. **(Reuben)** decides whether the slim NB3 style is the target for the whole cast or the five go back to house proportions. **Done in v15**, except as noted in the v15/v16 review.
- [x] **(Claude)** Staged the two v15 sakuga scenes: Rowan's insert as shot 4 of IR-1 on 264 (falls back to the map-event dive) and the Kyogre breach on 300 before the fight (not on the estranged route). The scene engine now keeps the live map instead of reloading it (017 `transfer_map`). Trial-script voice passes still wait for Gemini's per-quest marks.
- [ ] **(Gemini)** v15/v16 review (`gemini_recommends/REVIEW.md`, 2026-12-13): Reuben's direction is **Juno's sheet as the gold standard** for every overworld: hue-shifted outlines instead of black, lighter values, eyes with a highlight, 3-tone hair; Sable needs a visible face. Plan the cast in waves. Also: repo-relative paths instead of `/home/antigravity/...` in the remaining layouts; mark each of the 12 trial scripts voice pass / rework.
- [ ] **(Gemini)** v18 review (`gemini_recommends/REVIEW.md`, 2026-12-13): Wave 1 is a clear step up; carry the tinted outline through the clothes on Kestrel, Kaito and Sigrun (still near-black below the waist), and put Larch's glasses over his eyes or drop them; then Wave 2. Specs with a `# GENERATED by` header are rebuilt by `build.py`, so change the generator, not a layer. Remaining `/home/antigravity` paths: `tools/audio/*.py`, `tools/build_standalone.sh`.
- [x] **(Claude)** Merged the 12 v18 trial voice passes (story/45, story/46 → `123a/123b/123c_Quests_Cat_*.rb`), live branches and rewards kept, stage directions as `:map` lines (never shown). Pit Ringer now has the six bouts its design promised (five new Iron Pit fighters, then the Brass Formation) instead of a rematch with the Rib Road's Kadir.
- [ ] **(Gemini)** **Velmoran forms wave 2 art** (Reuben, 2026-12-13): the same asset set as v19 for BALTOY_1, CLAYDOL_1 (Ossaria, Rock/Ghost tomb idols), MURKROW_1, HONCHKROW_1 (Crownhaven, Steel/Dark gilt crows), KRICKETOT_1, KRICKETUNE_1 (Bug/Steel choir bells). Sketches and palettes in `design/VELMORA_FORMS.md`.
- [x] (2026-12-18: the order was already Dorian → Sigrun again since Revision 27 was undone; the caps were the old curve and are now the ones in force, validators unchanged at 0 errors) **(Claude)** `design/warden_gates.json` still describes the pre-reboot gym order (Gym 1 = Dorian, cap 15), so `validate_encounters.py` and the Revision 16 checks gate against the wrong Wardens. Rebuild it for Kaito → Sigrun from `design/POKEMON_BY_BADGE.md` (answers per stretch) and decide with Reuben what moves (e.g. Espeon/Sylveon from the Pell Playhouse Eevee before Kaito).
- [x] (2026-12-16, caps: `WRB.rekey`; gym order: `RG1`–`RG4` and `G5`–`G18`) **(Claude)** Bring `tools/harness/run_winrates.rb` / `winrates_r4.rb` to the post-reboot gym order and caps (Gemini v15 Finding 3) before the next balance pass.
- [ ] **(Gemini)** **Velmoran forms art** (Reuben, 2026-12-13): sprites for 12 species' form 1 (Tropius; Goldeen, Seaking; Drifloon, Drifblim; Trapinch, Vibrava, Flygon; Ledyba, Ledian; Bronzor, Bronzong): front/back/shiny/icons/followers, `<SPECIES>_1.png`. A design sketch with a palette for each is in `design/VELMORA_FORMS.md`; Tropius first. The data is in (Claude): until the sprites exist the game shows the regular ones.
- [ ] **(Claude)** Velmoran forms follow-ups (`design/VELMORA_FORMS.md`): 15 local trainers opted in (done); still: their win rates once run_winrates is current, a Nadir slot for Ledyba and an Antumbra slot for Bronzor, Codex and walkthrough pages, an Ossaria form. **(Reuben)** decides on boss teams (Ilsa's and Valen's Bronzong, Sigrun's Flygon).
- [ ] Codex: the class line on cards (CODEX_SPEC), post-game rematch tables (STORY_REMATCHES), gauntlets (G1 in the Ch14+ hub).

## 7. Captures and GIFs
- [ ] Ch14+ key-events GIFs need built maps. Until the maps exist, chapter GIFs use the cast/VS/backdrop harness.
- [x] Drop 13 villain VS GIFs re-shot with class plates (`cast/villains_1..2.gif`).
- [ ] **-> Gemini (REFINE_QUEUE hand-off, 2026-12-06 late).** Re-shoot older Warden VS GIFs (`docs/battle_captures/cast/wardens_*.gif`) so they show the new two-line class plates.

## Status: finale bosses agent (Bosses 113–115, Arceus rotation, Mega per trainer)
*Round 4 (2026-11-26): done and committed (42bcc83 refusals, 8077612 Voss, plus the docs commit). Nothing in flight.*
*Round 3 (2026-11-26): done and committed (eda5562 Arceus, 973f3b4 Valen, 814dd25 BALANCE). Nothing in flight.*
*Round 2 (2026-11-26): done and committed (509f526, 43c9c3e, fcdcb92 and the docs commit). Nothing in flight. See the two ticked §2 lines (Arceus, rest; Mega lore).*
*Round 1 (2026-11-25): done and committed.*
- Built: Bosses 113 / 114 / 115, the Arceus rotation and `:prism_turn` fix, one Mega per trainer; see the three ticked lines in §2 and the two open lines under them. Checks: `tools/harness/run_finale_bosses.rb` (63/63), `tools/harness/run_mega.rb` (78/79, a PBS data failure), `winrates_r4.rb` cells VALEN, VOSS, QH, VOSSC, BORI, ARC, ARCF, ARCM (BALANCE.md §9).

---
*Done items stay ticked for a week, then get cleared. Started 2026-11-22. This file replaces the old `design/WED_SPRINT_QUEUE.md`, which now just points here.*

## Status note: trainer coverage agent (2026-11-25, updated 2026-11-26)
- Done: `tools/trainer_gen/coverage.py` + `design/TRAINER_COVERAGE.md`; 263 generic trainers for Ch5–13, 94 for Ch14–18 (script rosters + gyms 13–17), 2 Ch19 roster rows; coverage 900 / 900 species and 54 / 54 regional forms, 0 level flags; validate 0 errors. Route rows can carry `v=` (a returning name: Hiker Dunstan v1, Hiker Bram v1, Bird Keeper Wren v1).
- Left: map events for every new trainer (their maps are unbuilt; 593/594's Ch5 trainers are already placed by the map builder); Ch19's remaining roster and Gym 18.

## Agent status: Ch15–21 + post-game engine hooks (Claude, engine-backlog agent)
*Finished 2026-11-25. Everything below is committed; the lines above in sections 3 and 5b carry the detail.*
- **Built:** Core `028_Interludes.rb`, `029_TimedPrompts.rb`, `030_Ceremony_Ladder.rb`, `033_Finale.rb`; Field Effects `013_FieldEffects_StoryHooks.rb`; Cutscenes `019_Scenes_Finale.rb`; Trials `013_Trials_Registry.rb`, `115_Quests_Postgame.rb`, `134_EventMons_Postgame.rb`, `154_Talk_Postgame.rb` (+ `TRIALS[:POSTGAME]` in 001, the post-game events in `design/TRIAL_EVENTS.yaml`); `mapgen/ruby/013_EchoFollow.rb`, `014_Hush.rb`, `018_Crownhaven.rb`.
- **Checks:** `PRISM_RUN_DIR=<private run dir with Trials linked> PRISM_COMPILE=1 ruby tools/harness/run_story_hooks.rb` (81 checks, all pass); `tools/harness/run_trials.rb` 202/202; Cutscenes selftest 207/208 (the one failure is 018_ExpressiveDialogue's `\pfe[dots]` balloon check, not these files). Real-engine smoke plan (no frames): `tools/harness/visual/ch21/009_StoryHooksSmoke.rb` (`--plan tap_hooks`).
- **Assumptions to confirm (Reuben):** Tier 3 opens at 3 Tier-2 clears (the proposal says "keystones" without naming them); T1-8 clears at 8 settled rumours (26 are registered); a Redeemed Kestrel leaves the K8 arena with no field after the tear-off; battles on the Hush (808) are silent too (`HUSH_MUTES_BATTLES`).
- **Found on the way (FIXED 2026-11-26):** the Gen 9 Pack's `AI New Move Rankings.rb` used an undefined `b` in eight AI scores (Barb Barrage, Infernal Parade, the burn-heal move, Stone Axe, Ceaseless Edge, Chilly Reception, Shed Tail ×2), so the AI never picked those moves; `~Prismfall Base Fixes/004_Gen9_BarbBarrageAI.rb` rewrites them at load (the two loop-scoped `b` uses are left alone).

## Agent status: Interlude I + Map Pass 2 (Lamplight agent)
- 2026-11-26, done and verified in the real engine (RESULT lines, no frames kept):
  - **Interlude I "Lamplight"**: `mapgen/layouts/story_interlude1.py` (story layer for 952 / 182 / 106 / 105), `mapgen/ruby/016_Staging.rb` (pfm_fade_out / pfm_flash / pfm_glow / pfm_face / ... for stage directions; a black fade holds across a transfer), `mapgen/ruby/017_Lamplight.rb` (the memory flash, the Bleed-touched Haunter: K2+3, no balls, no running, a loss restarts at the stair; Edda's boat; the lamp's sweep; night tone). Uses Core `028_Interludes.rb` loadout 1 (Honedge "Morwen" in front, Staravia, the starter swapped to the player's generation). `010_LamplightCapture.rb` loses the first Haunter battle on purpose (the retry loop), wins the second: CH5_STEP 13, V119 0, STORY_ACT 2, STORY_CHAPTER 6, S162, the PC's party restored at 182.
  - **255 Tap Chamber** (`cindervault.py`): bracketed narration staged; Brann reads the plate and has his closing lines by `:ch8_caldera`; actors leave on self switches.
  - **244 / 249** (Gemini's `cindervault_town.py`): `mapgen/layouts/story_ch8.py` adds My Father (step stays 4, `:gym7_open`), Whose Is It (needs CH8_STEP >= 6 AND S120; -> 7), Chestnuts (-> 8), the Five Bells evacuation on 249 and the ward's lines by V110. `mapgen/layouts/storylayer.py` is the shared upsert helper. **Re-run `story_ch8.py` after `cindervault_town.py`, and `story_interlude1.py` after any layout that rewrites 101/182/952.** Check: `tools/harness/visual/ch8/008_Ch8StoryCapture.rb` (three choice paths).
- Notes: the run_intro game's System.rxdata has no Prismfall switch names (the Debug "Install Prismfall maps" step), so switch page conditions are false there; capture plans that need them name them in memory (008 does). Gemini's `play_ch8_caldera` (017) hides 255 events 4..9 by id: still the six actors; its comment's "ev[10]/ev[11]" are now 13/14.
- 2026-11-26, the Ch5 stage-direction pass: 180 / 181 / 608 (commit 64bd0f3, checked in the engine) and 582 / 186 / 951 (143b374, checked in the engine: scanner -> CH5_STEP 3 with the invitation, the gala -> 7 -> the raid and tag battle -> 8, Rook on the stair) play their bracketed narration (pans, the airship shadow, the grille, the blackout block by block, the violet aftermath, the scanner, the gala and the raid, Rook on the stair). `layouts/story_ch5.py` holds 180/181/608 (run it to sync 608, whose Gemini craft carries events over; 180 via `wave10_towns_craft.py 180`, 181 via `lumen.py 181`); `lumen_interiors.py 582 186 951` regenerates the rest byte for byte. Check: `tools/harness/visual/ch5/011_Ch5StagingCapture.rb` (plans ch5stage_lowlight / ch5stage_spire). Still bracketed: 185's Arena model, 952's fallback text (the cutscene agent's), inline "(...)" asides inside spoken lines.
- 2026-11-26, Ch6–8 stage-direction pass: Ch6 and Ch7 have no built maps yet (nothing to stage). Ch8: the guarded exits and NPCs on Gemini's 240 / 243 / 249 turn the player back with a sound and a spoken line instead of a bracketed box (`storylayer.replace_lines`, from `story_ch8.py` STAGE); 185's Prism Arena model is a drawn vignette (`mapgen/ruby/019_Vignettes.rb`, eighteen pylons). Also added in `story_ch8.py` from Gemini's cindervault-core handoff: 243 The Hug (CH8_STEP 3 -> 4), 240 the Five Bells in the square (5 -> 6), 240 The Herald (8 -> 9, S121, WAR_STATE 1), 243 leaving (9 -> 10, STORY_CHAPTER 9). Real engine: `ch8/009_Ch8StagingCapture.rb` (all exits/NPCs/vignette) and `ch8/008_Ch8StoryCapture.rb` now plays the whole chapter, CH8_STEP 3 -> 10 (at the time Gym 7 was unbuilt and the run set step 5 itself; see Gym 7 below).
- 2026-11-26, **Gym 7, the Foundry (250-253)** is built: `mapgen/puzzles/foundry.py` has the model, the proofs and the runtime (`PFFoundry`, flags G7_* V335-339/435-437 S335-339/435-437), and `mapgen/layouts/foundry_gym.py` has the maps. 250 Gate Hall teaches pour/quench (Camper Flint). 251 Pour Floor and 252 Mould Floor hold the 7-move puzzle, Sooty's hints and reset, the bell-pulls, the cracked-mould vault (Elemental Seed x2, Charcoal, Brann's first hammer) and Garran / Ivar / Oda / Dain. 253 Warden Arena runs Brann's LOCKED fight, unchanged, via `Prismfall.gym_battle(pfm_gym(:LEADER_BRANN))`, then the Quench Badge, seven notes, TM35, CH8_STEP 4 -> 5 and out into the square. 240's Foundry doors (`story_ch8.py`, `storylayer.set_pages`) open on `:gym7_open`. `build.py --strict`: 0 warnings, proofs OK on the design and the built maps. Real engine: `ch8/008_Ch8StoryCapture.rb` WALKS the gym (BFS walker, USE on devices) and plays the whole chapter with no hand-set step, CH8_STEP 3 -> 4 (243) -> 5 (253, Brann) -> 6 (240) -> 7 -> 8 (244) -> 9 (240) -> 10 (243). `CH8_VAULT=1` also plays the vault and the bell-pull reset first. Queued for Gemini's visual craft (`mapgen/REFINE_QUEUE.md`).
- Left: Ch17 `AS_FORGE_REMEMBERS` (Trials owner). Gym 7 (to look at): the four trainers on 251/252 are off the solver's route, so the run fought only Flint and Brann. (2026-11-27: superseded by Gemini's maps, see "Status: Gym 7 on Gemini's maps" below; on them the route meets Garran and Ivar, Oda and Dain stay optional.)

## Status: Ch16–21 + post-game trainer PBS agent (2026-11-25)
*Running note so the work can be picked up. Source of every block: `tools/trainer_gen/gen.py`, the section "CH16-CH21 STORY FIGHTS, THE GROUNDS LADDER AND THE WARDEN'S GAUNTLET". Check with `python3 -I tools/check_script_trainers.py` (scripts vs PBS) and `python3 -I tools/validate_trainers.py`.*
- [x] Ch16: `[MERIDIAN_DIRECTORATE,Grane]` / `[...,Tull]` (Interlude IV, Lv 60–62, no Bag).
- [x] Ch17: `SUMP_BARON` Mother Gutter (partner v17 + the ledger fight v0), `[MERIDIAN_DIRECTORATE,Mallory]` + `[...,Kade]` (the barricade tag double), `GILDER_AUTOMATON` the Terrace Warden.
- [x] Ch18: `THORNGUARD` Captain Rowe (`[THORNGUARD,Captain Rowe]`, Lv 75–77).
- [x] Ch19: partners `[LEADER_SIGRUN,Sigrun,19]` / `[LEADER_MARISOL,Marisol,19]` rebuilt to the script; the lines (`ISENMAR_TRENCHER` Ulfa, Bersi; `ISENMAR_HIRDMAN` Hjalmar + Torunn, Styr; `ASHKAAR_SOLDIER` Garrok, Senna; `ASHKAAR_EMBER_RIDER` Vharn + Ashild, Kessa); the Toll `[ASHKAAR_OFFICER,Orrin]`; `[THORNWATCH,Brome]`. Maps 920–926 (mapgen/layouts/war.py) still call the Rev 18 "Soldier"/"Captain" blocks and stage the partner double on 926: re-wire them to the script.
- [x] Ch20: the Grounds Ladder, 12 challengers Lv 87–90 with 12 new classes (WEAVER, HARPOONER, STREAMER, FOREMAN, MOON_BROKER, WYRM_RIDER, LAMP_RUNNER, WELL_KEEPER, LANTERN_ACOLYTE, EMBALMER, WARDGUARD, CANTOR); roster table in story/39.
- [x] Ch21: Redeemed Kestrel partner = `[RIVAL_KESTREL,Kestrel,93/94/95]` via the new `Prismfall::Rival.partner_version(9)` (Core 006; "version 21" collided with K2 = 20–22); validator `RIVAL_PARTNERS`; BALANCE §5.
- [x] Post-game: the Warden's Gauntlet, `[LEADER_X,Name,98]` for 17 Wardens + `[LEADER_JUNO,Juno,60/61/62]`, Lv 96–100 (3 versions each).

- [x] Engine wiring: `Prismfall::GroundsLadder::ROSTER` (Core 030) now names these twelve blocks (it expected version-20 stock-class blocks that were never written); `Prismfall::Finale.partner` (Core 033) uses `Rival.partner_version(9)`.
- [x] Harness (winrates_r4 cells GUT, BARR, TWARD, ROWE, HIRD, EMBR, MIXD, TOLL, LAD6, LAD12): rates in BALANCE.md §9e; the Hirdmen's Standard was tuned (0 of 12 → 7 of 18), Hard untouched. The Gauntlet (v98) is not harnessed yet.
- [x] Maps 920 / 924 / 925 / 926 re-wired to the script's lines (2026-11-26; `mapgen/layouts/war_craft.py`, which writes those specs; `war.py` is marked superseded): 920 Ulfa, Bersi → Sigrun + PC vs Hjalmar + Torunn (`:FROZEN_LAKE`); 924 Garrok, Senna → Marisol + PC vs Vharn + Ashild (`:DESERT`); 925 Ulfa, Garrok → Sigrun + PC vs Styr + Kessa (map `:BLEED`); 926 is the beam clash only (the crest singles and the partner double are gone; the legend's four-outcome scene call is unchanged). The crafted terrain is byte-identical (retired events stay through the terrain pass). Real engine (`tools/harness/visual/ch19/010_WarLinesCapture.rb`, DEMO_PLAN=warlines; copy `maps_out/Data/system_prismfall.txt` and the maps into run_intro first, or the S605-607 pages stay off): all three doubles start with the right foes, field and partner (920 Hjalmar + Torunn on Frozen Lake with Sigrun; 924 Vharn + Ashild on Desert with Marisol; 925 Styr + Kessa on the Bleed with Sigrun), the 925 pair starts by sight after a d-pad step, and a win sets `pfm(:war_partner_done)`, V140 = 6 and the pair's self-switch. Harness note: the engine can ignore `timeout`'s TERM after a battle (map messages crawl under xvfb); kill its `pfcap-engine` pid. The Rev 18 Soldier/Captain blocks stay in PBS (`tools/harness/run_trainers.rb` still uses the Captains). Not placed: the Toll (892) and Thornwatch (870) maps aren't built.
- Left: the Ch16–18 script roster trainers (route classes; the coverage agent's note), map events for all of these (the Toll 892 and Thornwatch 870 need their maps), T1-6 "Quent's automated security" and the Concord Zero fights (the script only outlines them), art for the new classes (stand-ins are in Core 032).
## Status: Audio v4.3 wiring agent (2026-11-25) — DONE
*Checks: `python3 -I mapgen/map_audio.py --check`; `ruby "plugins/Prismfall Cutscenes/selftest/voice.ruby_stub"` (15/15); the Cutscenes selftest; real engine: `tools/harness/visual/audio/008_AudioCheck.rb` (plan `audiochk`, RESULT lines only, no frames; install the audio into the capture copy first).*
- [x] Commits 43a6ec2 (map audio, cue hooks, v5 BGS), 5c9b860 (VoiceTicker, cue matrix), 527e3a6 (REVIEW verdict), 9a3b1c1 (AUDIO.md §4b), plus the `Battle - Voss` Ogg fix (Essentials 21.1 never finds an `.mp3`). Trainer-type BGMs went in with f0c31c3, the VS lightning cue with afad6dd.
- [x] Real-engine run 2026-11-25: town → interior keeps the BGM and fades only the ambience; Rain swaps in and out on Saltmere; Poké Center keeps stock; `LEADER_TAMSIN` plays `Battle - Warden` then the stock victory theme; grunt eye contact plays `Theme - Hollow`; badge jingle; 21 `Voice - Juno` blips on a tagged line, 0 on narration, 0 with the option off.
- Left for others: see the "Audio follow-ups" line in §6.

## Status: Gemini art + cameo wiring agent (2026-11-25)
*Running note so the work can be picked up. Checks: `python3 -I tools/check_art_wiring.py` (0 errors), `python3 -I tools/validate_trainers.py`, the Cutscenes selftest.*
- [x] Checkpoint 1 (afad6dd): Core `025_CharsetAliases.rb` (NPC stand-ins + possessive guard, 30 more names incl. the 10 Drop-15 NPCs, rulers, Zara and all cameos; `TYPE_CHARSETS` for uniformed classes), Core `026_PlayerLooks.rb` (run / bike / surf / fish sheets), EBDX Bridge `010` (`VS_IDS` + `THEMES` for the cameos, Zara, the Reflection, 5 class busts; Interlude player bust).
- [x] Checkpoint 2 (f0c31c3, ab375cf): PBS types `LARCH`, `WENLOW`, `PUNK_ZARA` (+ the three Ch17/18 types) and `[PUNK_ZARA,Zara]` v0 (Lv 37) / v1 (Lv 77) from gen.py; `014_Portraits.rb` cast + `:surprised`; Interlude IV type `WENLOW`.
- [x] Checkpoint 3 (8a7156c): `tools/check_art_wiring.py`; Core `032_TrainerArtStandIns.rb` (17 artless classes battle in a stand-in's sprite).
- [x] Checkpoint 4 (de8cec1): `tools/overlay_reskin.py` in `package.sh` and `run_intro.sh` (the Gen 5 reskin ships and is captured; stale sheets are skipped; `PF_NO_GEN5=1` turns it off), `design/CAMEOS.md` "Art, wiring and event placement", REVIEW.md verdicts. Headless harness boot: PBS compiles, 0 exceptions.
- [ ] **-> Gemini (REFINE_QUEUE hand-off, 2026-12-06 late).** Left for the map builder: the eight unbuilt cameo venues and Zara's two (table in `design/CAMEOS.md`); Lin's night NPC on 106 (post-game). Amaria + Titania need a two-trainer cameo call (`Prismfall.cameo_battle` takes one trainer).
- [ ] **-> Gemini (REFINE_QUEUE hand-off, 2026-12-06 late).** Left for a capture (run_intro was locked): the player's run / bike / fishing sheets, one reskinned map (545's salt lake shore), one cameo VS screen.
- [ ] **-> Gemini (REFINE_QUEUE hand-off, 2026-12-06 late).** Art owed: the list at the end of `gemini_recommends/REVIEW.md` (17 class front strips, 22 overworld sheets, two Interlude back strips, `pose_THEODRIC` → `pose_AURELIUS`).

## Status: in-engine cutscene engine agent (2026-11-25)
*Running note so the work can be picked up. Checks: `ruby -c`, the Cutscenes selftest (`cd "plugins/Prismfall Cutscenes" && ruby selftest/harness.ruby_stub`, ~3.5 min), real engine: `tools/harness/visual/ch5/009_Ch5VaultCapture.rb` (plan `vault`; `VAULT_NOREC=1` for RESULT lines only) and `tools/harness/visual/cutscenes/008_SceneCapture.rb` (plan `scenes`, `SCENE_IDS=...`).*
- [x] Checkpoint 1 (65d4094): `017_AdvancedAnimations.rb` installed (`[PF]` marks Claude's changes); `016_Movies.rb` is the `pfm_cutscene` registry (no `.ogv`) with `SCENE_BGM` / `SCENE_SE`; 13 selftest checks.
- [x] Checkpoint 2 (1e70b09): 952's event calls `pfm_cutscene(:SH1)` once with the text as fallback (`mapgen/layouts/lumen_interiors.py`; run `layouts/story_interlude1.py` after regenerating that spec); vault flow CH5_STEP 8 → 9 → 12 passes in the engine (scene, photosensitive, scene removed); `:CH2_PAGEANT`, `:CH8_CALDERA`, `:WAR_CLIMAX`, `:CH9_UNMASK` play under `preview: true` and restore the game.
- [x] Checkpoint 3: REVIEW.md verdicts, §6 lines above.
- [ ] Not done: a debug-menu entry to preview scenes; restaging the ten stand-in scenes (needs their maps); no skip key inside a scene.

## Status: expressive dialogue + chapter cards + playscripts agent (2026-11-25)
*Running note so the work can be picked up. Checks: `ruby -c`, the Cutscenes selftest (sections "expressive conversations (018)" and "chapter opening cards (020)"), `python3 -I tools/playscript_merge.py --check`.*
- [x] Checkpoint 1 (f3ad96a): `plugins/Prismfall Cutscenes/018_ExpressiveDialogue.rb` (two-speaker portrait stage with no portrait movement, opt-in emote balloons `\pfe[kind]` / `[emote: kind]` capped at 3 a conversation, opt-in overworld acting `\pfp` / `\pfa` / `pf_nod` / `pf_pose`; hooks `Portrait.open`, so `014_Portraits.rb` is unchanged) and `020_ChapterOpeningCards.rb` (`pf_chapter_card(n)` once a save; automatic when a map event sets V102; off under `DEMO_PLAN`). 46 selftest checks.
- [x] Checkpoint 2 (c1138b3, fb66ff0, 12d6be2, b232adc, c2e7a45): the playscripts' presentation layer merged into all 22 story scripts with `tools/playscript_merge.py` (box cuts, `[name: X]` holds, `[emote: kind]` cues, whole-sentence stage directions on their own lines); the words are untouched (token-for-token check per file). The 769 reworded lines were not taken; the list is `python3 -I tools/playscript_merge.py --check --report /tmp/div.txt`. `story/13_CUTSCENES.md` has the conventions; REVIEW.md has the three verdicts; the Codex is rebuilt (dist_web left uncommitted).
- [ ] For the map builders: map events can now use `\pfe[kind]` (the scripts' `[emote: kind]`), `\pfp[pose]`, `\pfa[act]`; the Ruin Route's first event should call `pf_chapter_card(:RUIN)`; existing maps keep their one-box-per-old-line text until they are rebuilt from the cut scripts (scriptpour picks the cuts up for the three townsfolk sections on the next build of 100 / 126 / 140).
- [ ] Real-engine check not run (run_intro was locked by other agents for 16 minutes): the plan is committed (d81d4d6). Run it with the lock held: `bash tools/harness/visual/intro/run_intro.sh --capture "$PWD/tools/harness/visual/speech/009_ExpressiveCapture.rb" --plan expr` (RESULT lines in demo.log: the stage sides, two balloons, the stance and step-back, nothing left after the event, the Ch3 card in full, the automatic Ch4 card on V102 = 4); then delete `/home/claude/run_intro/frames/ch0_expr` and `captures_keep/ch0_expr`. Done otherwise: selftest 228/228, voice selftest 15/15.
- [ ] For Reuben: keep or drop the ACT title cards now that chapter cards carry the act name; `Prismfall::Expressive.auto_face` is off (speakers are not turned toward each other automatically); 14 lines where Gemini wants a face for a plain speaker (Dominar Hrothgar, Coll, Calla).

## Reuben's calls, 2026-11-26 ("ur call" on all seven; decided by Claude)
- [x] Act title cards: keep END OF ACT as the act's closing beat; drop the separate act-opening card where the next
  chapter card already names the act (dialogue agent). Done f43b3daf: "ACT I" on 100 and "II — IMPRINTS" on 106 gone;
  on 106 END OF ACT I now plays before V102 = 6, so Chapter 6's card follows it; scripts 20/24/27/32/36 write
  `CHAPTER CARD` lines in that order. Real engine: PF_ACT1_END (V102 5) then CH06 (V102 6).
- [x] The 14 lines where Gemini wants a face for a plain speaker (Hrothgar, Coll, Calla): portrait where the art exists,
  plain where it doesn't (dialogue agent). Done af169c9b: 11 tagged (Coll 3, Calla 1, Juno 1, Sahar 1, Hrothgar 5; all have
  art); Hallgerd / Tavi stay plain (no art). 014 `labels:` keeps Hrothgar's face on his `[name: Dominar]` lines.
- [x] Auto-turning ("depends on the context"): two characters talking to each other turn toward each other; whoever is
  addressing the PC keeps facing the PC (dialogue agent, 018). Done 27906d0c: `auto_face = :context` is the default
  (the event the player talked to, or one next to and facing the player, keeps facing them; a line answering the PC
  turns nobody; the player is never turned); `pf_auto_face(:off / :always)` per conversation. Real engine: Juno and
  Kestrel turned to each other, nobody turned on the PC's line.
- [x] Ch5 Shatter: no Lowlight cutaway (as story/24 writes it); `SH1_LOWLIGHT_CUTAWAY` stays off.
- [x] SPINE.md / MEGA_EVOLUTION.md: one Mega per trainer, one Z-move per side.
- [x] Post-game: Tier 3 at 3 Tier-2 clears; T1-8 at 8 settled rumours; the Hush silences battles too. Kept as built.
- [x] Playscript rewordings (769 lines): not adopted; the canon stays (mostly punctuation and style; the real rewrites,
  e.g. Bastian's Ch14 procession line and Voss's Ch11 line, weaken them). Closed.

## Status: real-engine art checks (Claude, 2026-11-26)
- [x] Player movement sheets A/B (walk, run, bike, surf, fish, surf-fish), Venam's VS screen, Wyrm Rider Tova's intro strip, map 545 reskinned, Chapter 3/4 cards, the Juno–Kestrel expressive conversation. Plans: `artcheck` (new, 008) and `expr` (009; it hung on the start map's name-entry autorun, fixed).
- [x] Fixed: chapter card text is centred on its drawn glyphs (the act line sat on the top rule); run_intro now installs the Gen 5 reskin after `merge_tilesets` (before this, every capture showed the old tiles); Core 025 stale 926 aliases out, `TYPE_CHARSETS` covers the Ch19 classes.
- [ ] **-> Gemini (REFINE_QUEUE hand-off, 2026-12-06 late).** Art for Gemini (appended to `art/HANDOFF_GEMINI.md`): Venam's strip has no irises in its rest frames; `PARTNER_GIRATINA` has no art (the one `check_art_wiring` error); optional seated surf-fish sheets and a centred speech windowskin.
- [x] Not mine, noted (coordinator 2026-11-26): `HROTHGAR` is never battled (the Toll is Orrin, the pass-guard), so his front strip / bust need no trainer type or VS id; they stay for portraits and cutscenes. `war_craft.py` now gives Sigrun, Marisol and the Dominar their own sheets (7bf15ca0; Map928 rebuilt).

## Status: dialogue agent, Reuben's calls (2026-11-26)
- [x] All three calls done and committed (f43b3daf act cards, af169c9b portraits, 27906d0c auto-turning). Cutscenes
  selftest 234 / 234. Real engine (`tools/harness/visual/speech/009_ExpressiveCapture.rb`, plan `expr`): the two-NPC
  talk (two-speaker stage, balloon, step back, turns) and 106's finale (END OF ACT I, then Chapter 6's card) as
  expected; frames looked at and deleted. Codex rebuilt (dist_web left uncommitted).
- [ ] Map builders: when Acts II-IV's closing events are built (Ch9 294, Ch13 340 done 2026-12-02 in `story_ch13.py`, Ch17 docks), play END OF ACT before
  setting V101 / V102, as the scripts now write; the chapter card follows by itself. The Ruin Route's first event calls
  `pf_chapter_card(:RUIN)`. Layouts that name Hrothgar's lines need `SE.NAMES['HROTHGAR'] = 'Dominar'` (or the
  registered "Dominar Hrothgar") so the `[name: Dominar]` holds keep his face.

## Status: Chapter 7 "The Quiet Ward" agent (2026-11-27)
*Running note so the work can be picked up. Checks: `python3 -I mapgen/puzzle_check.py`, `ruby -c`, real engine `tools/harness/visual/ch7/`.*
- [x] Gym 6 proofs on Gemini's built 230-232 (4bb543e9): `mapgen/puzzles/infirmary.py` (230 2 moves, 231 7, 232 16 / 3264 states, rating 6 at its cap; no soft-lock; Quiet Alcove mastery 19 moves).
- [x] Story layer (fc9efd4a, 837ade58): `mapgen/layouts/story_ch7.py` + `mapgen/ruby/021_QuietWard.rb` on Gemini's 220 / 223 / 230 / 233; MERIDIAN_DIRECTORATE "Officer" v7 + v77 for 621 (c013fba2). Engine: the second half (Gym 6 walked, Corvin, the Ward Night, the close) passes.
- [x] Real engine (`tools/harness/visual/ch7/010_Ch7StoryCapture.rb`, plan `ch7story`): CH7_STEP 1 -> 2 (223 Quiet Ward) -> 3 (J2, :ch7_ledger; reassure and name_him both played) -> [648 by hand] 4 -> Invoice -> offer 3 refused -> Gym 6 walked -> 5 (233) -> Ward Night -> 6 -> close -> 7, STORY_CHAPTER 8. By hand only: 0 -> 1 (633) and 3 -> 4 + S119 (648). GO_SWEET_TOOTH fired on a third acceptance in an earlier run. GIF: docs/cutscene_previews/ch07_key_events.gif (199987d7). REVIEW verdict ec9c935d.
- [x] (2026-12-04, Ch6-8 agent) Maps 632 / 621 / 630 / 634 / 633 / 648 / 644 now carry the script's beats (story_ch7.py): "Down" on 633's cage (0 -> 1), Brother Wick on 648 (3 -> 4, S119), the Escort on 621, the medicine-runner at dusk on 220; the plan's hand-set steps are gone (see the Ch6-8 status below). Was: when 633 / 648 exist, stage "Down" and "Brother Wick" there (V127 0 -> 1, 3 -> 4) and drop the plan's hand-set steps. The Quiet Ward intro is not in the GIF (it plays inside the door walk). A roof for 223 (requested from Gemini). Packaging/captures must run `mapgen/export_tilesets_rxdata.py` (Gym 6 switch names).

## Status: Gemini overnight integration audit (5f233ad2..d543a354) (Claude, 2026-11-27)
*Running note so the work can be picked up. Checker: `python3 -I tools/check_map_events.py --range 5f233ad2..d543a354`.*
- [x] `tools/check_map_events.py`: static checks of every spec event (trainers + versions, methods, items / species /
  moves, flag names + numeric id collisions, registries, charsets, transfers, ruby syntax). Gemini's 86 specs: 0 errors.
- [x] flags.yaml: Gemini's G5 / G6 / G8 / G9 / D11 / 576-581 ids registered (67799dbe); G7 left to the Gym 7 agent.
- [x] Story layers re-run in a private copy (interlude1, ch5's 608 sync, ch8 on 240/243/244/249; dovetail.py + wave14 craft
  for 109/110; circuit_gym.py for 193): every spec and npy reproduces byte for byte, nothing to rebuild.
- [x] Art: Core 026 now uses `PLAYER_*_surffish_offset` for surf-fishing (fallback: the fishing sheet); check_art_wiring
  0 errors (HROTHGAR's 2 files stay unwired, as noted).
- [x] Strict build of 67799dbe in a private copy: 217 maps, 0 warnings, every puzzle proof ok (G7 ported), all 217
  committed Map*.rxdata reproduce byte for byte. The committed shared outputs (mapinfos, map_metadata, connections,
  Prismfall Maps/*.rb) are stale: they lack Gemini's new maps (the coordinator's regen covers it).
- [x] Real engine: Ch0 ferry on the re-tiled 109 (Prologue, Edda, Voss, PRO_FERRY_DONE, gangway to 100, the customs
  line; plan intro/012, `--plan ferry`), Ch5 vault (CH5_STEP 8 -> 9 -> 12), Interlude I (-> 13, Act 2, party restored);
  one message-box frame with Gemini's centred `speech hgss 1` looks right; both looks resolve surf_fish to the new sheets.
- [x] Cutscene waves 4b / 5a: nothing installed or wired, so nothing plays twice; verdict per beat in REVIEW.md (ferry and
  608: ours stays; Ch4's two: neither plays until a Ch4 layer exists; Zenith council: not canon; Briar Court: Ch9-10).
- [x] Strict build again at 4b8f8728: rxdata all reproduce; it now fails only on the new REACH check (23303dea, 20
  out-of-reach events on 145 / 154 / 244 / 249; none on Gemini's overnight maps) - the systems agent's to triage.
- [x] REVIEW.md verdicts appended for every non-chapter-agent proposal of the 15 commits.
- [ ] Cutscene pass (queued): adopt `:CH5_LOWLIGHT_VALEN`'s staging on 608 alone, with story/24's words, retiring the
  duplicated Rook / Voss / Valen talk pages; Ch4 layer to take `:CH4_EBB_STOPPED` / `:CH7_FROSTWICK_HEARTH`'s staging.
- [ ] Found, not ours to fix (queued in REFINE_QUEUE for Gemini): 160 has no exit into 580 (the Lock Road is unreachable);
  521's tutor typo (shimmed); 541 / 525 count a run as a win.
- [ ] Story gaps for a chapter pass: Ch4 has no story layer (V124 CH4_STEP is never set; K2, the eel stall, the strike
  vote, the Night the Ebb Stopped and 573's bard are unstaged); Ch5's "Juno rejoins at the Four Ways" (594, CH5_STEP
  1 -> 2, the follower) is unstaged, so 582's gate scene has Juno talk without her having rejoined.

## Status: Chapter 6 staging agent (2026-11-27, finished 2026-12-02)
- [x] Ch6 staged on the built maps: `mapgen/layouts/story_ch6.py` (story layer over Gemini's Duneholt / Ossaria
  layouts, 608 and 180), CH6_STEP 0 -> 9 as FLAGS.md, the script's words, bracketed narration staged. Includes the
  180 <-> 612 Mainline link, 180's after-the-Shatter lines, 206's gallery shut through Ch6, the Dig's door at step 4.
- [x] PBS: `[MERIDIAN_DIRECTORATE,Sergeant,6]` and `[HOLLOW_GRUNT_M,Bereaved,7]` (gen.py, 3 versions each); barks for
  Sahar's Effigy and K3's Doublade (Z-Power 006).
- [x] Gym 5 proof `mapgen/puzzles/dig.py` on the built 210-212 (5 moves, no soft-locks; in MODULES).
- [x] Real engine: `tools/harness/visual/ch6/010_Ch6StoryCapture.rb` (plan `ch6story`) walks CH6_STEP 0 -> 9 with no
  step set by hand (Gym 5 walked, both ends of :ch6_drillsite's sanctuary branch, K3, STORY_CHAPTER 7). GIF:
  `docs/cutscene_previews/ch06_key_events.gif` (1.4 MB).
- [x] (2026-12-04) 602 Candle Down and 603 the Highwold: the script's beats on Gemini's maps (story_ch6.py), its six routes.py trainers already placed by Gemini; walked in the Ch6 run.
- [x] All three `:ch6_drillsite` branches walked to the chapter close (`CH6_CHOICES=0,0,1,0` / `0,1,1,0` / `0,2,1,0`:
  Sergeant v6, Bereaved v7 + the Mandate Pass, sanctuary). Not walked: 612's "someone_else" testimony branch, the K3 /
  Sahar retry lines after a loss.
- [ ] Owners: `[612]` / `[613]` encounter tables; MANDATE PASS and DUNEHOLT RUBBING item entries (descriptions in the
  script); register S552-S555 / S576-S581 / V551 in flags.yaml (Gemini); art and dressing in REFINE_QUEUE's Ch6 note.
## Status: battle-systems backlog agent (2026-11-27)
*Running note. Checks: `run_finale_bosses.rb`, `run_story_hooks.rb`, `winrates_r4.rb` ARC* cells in a private run dir.*
- [x] Ogerpon on Juno's J4 (168e8c2e); Aurelia 824–826 WATER_SURFACE (996b5b54); Ruin Inverse overlays (133ace4c); Ch11 harpooners checked (b8be22d0).
- [x] Arceus extras (BALANCE §7 / §9b "Best-field skip"): the best-field skip at a break (every difficulty, as §7 step 2 says) and Casual's 2-round telegraph (acd3c03d); `:bossboost` HP marked superseded (the 11-26 bar-HP fractions replace it). The skip cost Bound / Gilded / Hard War / Hard Judgment their bands; `ARCEUS_VARIANT_HP` took bar HP back there only (Bound 0.8 / 0.8 / 0.75, Gilded 0.7 / 0.7 / 0.65, Hard Judgment 1.2, Hard War 0.3). Standard prepared 15–33%, Hard prepared 9–16% (120 fights where borderline), typical Standard 2–12%, Hard 0–2%. `run_winrates.rb` gained `PRISM_SEED_OFFSET`. `run_finale_bosses.rb` 98/98, `run_story_hooks.rb` 0 failed.

## Status: Gym 7 on Gemini's maps (Claude, 2026-11-27)
- [x] Gemini's crafted Cindervault Gym (`layouts/cindervault_gym.py`, 250-253) is canonical; ours (`foundry_gym.py`) is
  superseded (note at its top; it refuses to run) and its three stale previews are removed.
- [x] `puzzles/foundry.py` rewritten for Gemini's geometry (ASCII grids of the built floors, V335-339 / S335-339 /
  V435-437 / S435-437, the shared quench V338). `build.py`: all puzzle proofs pass, design and built: 250 in 2, Pour +
  Mould Floor in 7 (no soft-lock, needs C2 and a quench), vault in 3, both traps real (also on the built maps).
- [x] `story_ch8.py`: 253 "Warden Brann" gets the script's scene (portraits, seven notes, quench lines, quest line,
  CH8_STEP 4 -> 5, out into the square for the Five Bells; Gemini's LOCKED battle call unchanged); 240's Foundry doors
  land on 250 (12, 22). Run it after `cindervault_gym.py` (REFINE_QUEUE note for Gemini).
- [x] Real engine (`ch8/008_Ch8StoryCapture.rb`, `CH8_VAULT=1 CH8_WATCHED=1`): the whole of Ch8 with no step set by
  hand, 3 -> 4 (243) -> 5 (253, Brann) -> 6 (240) -> 7 -> 8 (244) -> 9 (240) -> 10 (243), STORY_CHAPTER 9; the gym
  walked with the vault (Elemental Seed x2, Charcoal, S339) and the Mould-Runner's reset; Flint, Garran, Ivar, Brann.
  The walker now also counts a target that the plan's USE press starts by itself (253's causeway faces Brann).
- [x] `:ashkaar_watched` (story/29 line 146): 240's "Oath-Guard (escort)" at (31, 38) shows when the flag is set (checked
  in the engine with the flag set by hand) and leaves at CH8_STEP 10.
- [x] (2026-12-04) `:ashkaar_watched` setter: 652's oath-gate "Say True" (story_ch8.py), its "(Say nothing.)" branch; the
  escort on 240 is now read in the walk with the flag set by the oath, not by hand.
- [x] `docs/cutscene_previews/ch08_key_events.gif` (1.42 MB, 35 frames from a sparse real-engine run; frames deleted).

### Reach checks + Trials on the new maps (Trials agent, 2026-11-27) - status
- [x] `mapgen/reach.py` STANDON / REACH in `build.py` (23303dea; lines 16-17 above).
- [x] Cindervault Trials (1235d14e): Adequate Swords, Seven Bouts, the Trial of Truth de-stubbed (121 / 155), Kosk / Forte /
  the owner / Pyke / Oath-Scribe patched, Kessa / Halden / Brann (Ch17) placed; 240 244 247 rebuilt; run_trials 223/223.
- [x] Encore (154, Dorian patched) and the Causeway Matriarch (560, new event) placed (9f0a7816); Afraid of Heights
  (248, Recruit Tamm: three spars with his Trapinch, then the Noibat) de-stubbed and placed (002c3acf). run_trials 227/227.
- [x] `--strict` green again (07856ad9): 244's Elder Smith moved off the Cider Cask's only tile (story_ch8.py); 145 and
  249 (Gemini geometry) are `KNOWN` in reach.py and queued in REFINE_QUEUE. TRIALS_WIRING status cells updated.
- [x] Engine capture `tools/harness/visual/ch8/010_Ch8TrialsCapture.rb` (real engine, the built 240 / 247 / 248 events):
  Adequate Swords offer -> Kessa's battle (:VOLCANIC) -> the Oath-Scribe's court ('excellent') -> home (Metal Coat, sign
  ready); Seven Bouts done (7 bouts, Ilka's a double, Corran on :DRAGONS_DEN; Charcoal, Fire Stone); Tribune Halden hidden
  until the Trial, then Pyke's Trial of Truth -> the Halden duel -> done (Flame Orb); Tamm's offer and first spar.
- [ ] Left: The Egg Run (needs the Cinderhorn, 664); Rimeholt's two stubs (Eleven Years at One Hole 300, the Harpoon Rite
  306) and the postgame stubs on 306 / 308; 145's wings (the Octave's Vesper) wait on Gemini (REFINE_QUEUE).

## Status: Ch9 / Ch10 staging agent (Claude, 2026-11-27)
*Running note. Checks: `python3 -I mapgen/layouts/story_ch9.py && python3 -I mapgen/layouts/story_ch10.py` (idempotent, either
order), `build.py 260 261 263 270 274 280 281 283 284 290 293 294 --no-preview`, every event script `ruby -c` clean; puzzle
proofs `mapgen/puzzles/pit.py` (Gym 8) and `heartgarden.py` (Gym 9), in MODULES, cached in `puzzles/proof_cache.json`.*
- [x] Ch9 story layer `mapgen/layouts/story_ch9.py` (260 arrival, the Pit's door shut until K4, the Gutter Book shut at
  6-9; 263 roll-call / free roam / The Bracket / the Open + K4 / The Vote + tag battle / Mandate Jurisdiction / A Seat to
  Fill; 270 / 274 Kaito, Odessa, guide; 261 bulletin; 294 Interlude II + END OF ACT II). Commit 66a96fd1.
- [x] Ch10 story layer `mapgen/layouts/story_ch10.py` (261 Morning + scanner arch; 284 arrival; 280 herald, townsfolk,
  inbound warps; 281 Circular, Gazette, the cot; 283 Thornguard, gym doors shut until 8, out to 294; 294 Three Claimants
  / You Knew / She's Listening / Little Gardener / Dear Uncle Rowan; 290 guide; 293 J3). Commit 66a96fd1.
- [x] Gym 8 / Gym 9 proofs (commit c3d8dfd0): 271 / 272 / Marrowgate / 290-292 / Bower proved on the built maps; 273's
  soft-lock check is bounded (1M of >12M boulder arrangements).
- [ ] Real engine: `tools/harness/visual/ch9/010_Ch9StoryCapture.rb` (plan `ch9story`) and `ch10/010_Ch10StoryCapture.rb`
  (`ch10story`); then the two key-events GIFs (`docs/cutscene_previews/ch09_key_events.gif`, `ch10_key_events.gif`).
- [ ] Unbuilt maps and what they need: `mapgen/REFINE_QUEUE.md` (Ch9/Ch10 note): 660, 661, 602, 672, 264, 265 / 692, 688,
  680, 690, 699, 698, 684, 685, 681, 693, 708, 682. The capture plans set those steps by hand.
- [ ] Left: mid-battle barks for K4 (Scizor, Doublade), Kaito (Memory), the tag battle's Cave turn, J3 (second Pokémon by
  `:ch7_ledger`, stage 4, Tsareena) in `PrismfallSpeech::BARKS` (Z-Power 006); the scanner arch on every other Pokémon
  Center door (only 261 / 281 have it); the announcer's three town lines (door, Mart, after a heal).

## Status: Chapter 4 "Both Ways" staging agent (2026-11-27)
*Running note. Layer: `mapgen/layouts/story_ch4.py` (V124 CH4_STEP); scenes `plugins/Prismfall Cutscenes/021_Scenes_Ch4.rb`.*
- [x] Checkpoint 1 (823fde58): Gemini's Ch4 staging as four registered scenes (story/23's words); Ebbmouth Bereaved v1/v2; Teo's LoseText; K2 / Marisol send-out barks.
- [x] Checkpoint 2 (38792de0 ... 9b1c04dc): `story_ch4.py` on 160 161 164 166 167 170 174 561 562 566 570 571 573-575 577 578 (CH4_STEP 0-7, S111, S112, V108, V102 = 5); build 0 warnings, check_map_events 0 / 0, reach 0; re-run clean on Gemini's Center v2 (desks re-seated 0db4ecbb; take_events kept).
- [x] Ch5 gap (080e14d6): 594 "Juno at the Four Ways" (CH5_STEP <= 1 -> 2) in `story_ch5.py` (patch, tag ch5; 608 sync unchanged).
- [x] Gym 3: `gym_battle(pfm_gym(:LEADER_MARISOL))`, award_badge, TM03 were wired; proofs `puzzles/tidelock.py` (g3_practice, g3_basin) pass; added the openers by `:ch4_teo`, the third note, Lucky's bark, the door shut until CH4_STEP 5.
- [x] Real engine, full walk (`tools/harness/visual/ch4/011_Ch4StoryCapture.rb`, 2026-12-02 22:09, slot A, 879 s; maps unchanged since): the four registered scenes play (570 gate, 573 bard, 160 arrival, 167 vote); CH4_STEP 0 -> 1 (561 K2 with its intro, :kind, S111) -> 2 (eel stall) -> 3 (the vote) -> 4 (the Night: Bereaved v1 double, Teo v0, :confront, S112, V108 2 -> 1; the kitchen, Cellar Key; 166 Bereaved v2 x2) -> 5 (the morning after: Smoked Char, Big Pearl) -> 6 (174 Marisol: badge 3, TM03) -> Pick One -> 7 (161 Larch's Tide Tables) -> STORY_CHAPTER 5 at the Gale Post desk; then Ch5 CH5_STEP 0 -> 1 (591) -> 2 (594 the Four Ways) -> 3 (582, GALA INVITATION). No step set by hand. Hand transfers: between maps, into 174 (the basins are not walked; build.py's g3 proofs pass), and 160 -> 580 (still no exit on 160's east edge at d891f1ec+: Gemini's P0 stands).
- [x] `docs/cutscene_previews/ch04_key_events.gif` (1.8 MB, 61 frames: the gate, K2, the arrival, the eel stall, the vote, the Night, Gym 3). Frame folders deleted (both slots). Fixed on the way: nil IF conditions (c90ff1fb), the Night's tone after pfm_glow and the kitchen blocking the cellar (9b1c04dc).
- [ ] Left: Larch's Tide Tables is not in the GIF (it autoruns on entering 161, before the plan started that segment); only the :kind / :confront path was walked (:report / :keep_secret and the two whiteout restarts are built, not run); Gym 3's basins are not walked in the engine; Juno is an implied companion from 594 (a real follower needs pfm_juno_part at Ch6's 608 goodbye and stand-ins on 185 / 186 / 193); a punt charset for Pella.
- [ ] For other owners: nil-returning IF conditions (`IF('pfm_get(:x)', a, b)` runs neither branch) also in story_ch11.py (lines ~72, 230, 863) and story_ch13.py (~325); Bersi's page after S112 on 168 is the Trials' (`pf_trial_talk(:BERSI)`).

## Status: Chapter 11 "The Thaw" + Rimeholt Trials agent (Claude, 2026-11-27)
- [x] Ch11 story layer on Gemini's Rimeholt / Whalebone Keep: `mapgen/layouts/story_ch11.py` (300 301 303 304 306 307;
  f8d297f5, 00ee61bc): the 303 arrival (1 -> 2), the drill and "Toes" (2 -> 3), townsfolk in the script's words, Eirik
  in the Mead Hall, "Red and Climbing", Tage's console, "Securing the Lattice" + "It's Proof" (-> 5), tower four and
  Kyogre (-> 6), the court and `:ch11_anja` (-> 7), the three days' side content, the third day (-> 8, WAR_STATE 2).
  `mapgen/ruby/022_Rimeholt.rb` keeps the Thaw night's tone. REFINE_QUEUE: the note for Gemini (309-318, 700-731, Gym 10).
- [x] Rimeholt Trials (4d17d494): Eleven Years at One Hole, the Harpoon Rite, T2-5 Crown of the Hoarwood (locked until
  701 / 760 exist), T3-1 The Thawed Sea (Kyogre on 308; 783 / 726 unbuilt). run_trials.rb section 11: 253/253.
- [x] STANDON 132 / 546 (b737bcfa); packaging gate (04cfadf0).
- [x] 2026-12-02, on Gemini's Batch 3I (3528e6ca, 00237301, f1112d5a, fb05caea, 9d7d18c3): 309 (the ice goes, the Lake
  Breathes, the sprint with three rescues, Alexandra's Crystal Sleep), 314's dawn, Gym 10 (Anja via
  `Prismfall.gym_battle(pfm_gym(:LEADER_ANJA))`, badge, TM13, -> 4; Liv's first fall; 315's safety lines), the 318 gate.
  Proof `mapgen/puzzles/lakehall.py` (310 / 311 / 312 / 315; 312 is over the state budget, WARN). Anja's WardenLines.
  Trials report 260/260. Strict true/false in the tower watchers and Liv's fall (a nil branch looped her autorun).
- [x] Real engine 6edc71d5: plan `rimeholt11` walks CH11_STEP 1 -> 8 on the built maps (only Frostfang 704/705 by
  hand), Gym 10 walked with 0 falls, Eleven Years done; `docs/cutscene_previews/ch11_key_events.gif`.
- [ ] **-> Gemini (REFINE_QUEUE hand-off, 2026-12-06 late).** Left (Gemini's maps): the roads 700-731 (REFINE_QUEUE 7797377f), 309's ice tiles for the real crack-run sprint,
  312's state budget; Ebbmouth's strike on the Ch4 owner's 160 / 167.

## Status: Gemini 11-27..12-02 audit agent (Claude, 2026-12-02)
*Running note. Scope: Gemini's 21 commits 93247888..3fc04bc8 (authored "Reuben D'cunha"): static checks, Centers, player
sheets, chapter cards, proposals, tilesets, private strict build.*
- [x] Checkpoint 1 (6c36b8ee): flags.yaml registers G13/G14/G15/G17/COGS ids; mapgen/ruby/024_LegacyCalls.rb (pbHasItem?);
  Choices.is?; check_map_events read/write-aware flags + run-time bootstrap defs; chapter cards per Gemini's 12-01 proposal.
- [x] Checks: check_map_events over Gemini's 84 changed specs (and all specs) now ERROR only on Gemini's missing G13/G14
  charsets (658 pages) and two unregistered Trials talk keys; tileset waves: no ID shifts, 7 tiles left as invisible
  walls; Centers (21, incl. 421): nurse / PC / counter / doors / exits / our story events all fine statically and by
  reach.py; private strict build of HEAD: 289 maps, all committed Map*.rxdata byte-identical, one strict failure (300
  "Securing the Lattice" -> 309 (21, 16) blocked, Ch11's). REVIEW verdicts 1b932e58; REFINE_QUEUE for Gemini 569007ee;
  old interior layouts can no longer overwrite Gemini's Centers (86c9f982).
- [ ] Ours, left: Trials talk keys `:AN_GIMMIGHOUL_COINS` (380 lantern-priest) and `:ABBESS` (440) are called by Gemini's
  maps but have no TALK entry (the quests are stubs; the maps fall back to plain lines).
- [x] Player looks in the engine (artcheck looks,fish): fishing, surf, surf-fishing for A and B all draw right.
- [x] Widened to the afternoon push (d891f1ec): flags registered + checker range rows / table event-mons / merged scenes
  (7f429f6e); 25 Centers re-checked after the PC polish (all fine); PLAYER_C-F sheets valid but unwired by design;
  title art only; cameo art checked; strict build of the new HEAD in a private copy: 355 maps green, all committed
  maps byte-identical. Gemini notes bac806e2 / fc6e9e93 (Underveil town ids collide with Gym 17, 423 quest id, 43 maps
  with invisible-wall tiles, 471 Rock Climb, G13/G14 charsets still missing).
- [x] Engine (slot B, 12-02): heal at 241 and 401 through the counter (party full, pokecenterMapId set, one heal each),
  401's broadcast screen runs `Choices.is?`, both exits land at the parent's door; chapter cards CH23 / CH14 play with
  three centred lines. Plans kept: `tools/harness/visual/audit/009_AuditCenters.rb`, `010_AuditUI.rb`.
- [x] Batches 6B-6L and UI waves (b6baa1a0, 09bc22db, aea39376): every flag id the 477 maps use by number is registered
  (Underveil town's excepted: it collides with Gym 17); `pbPlayCry`, `Trials::Talk.exists?`; REVIEW 324f4975 / 7b58cd01;
  Gemini notes cefe8204 / 8115dbca (708 Invalid next, 785 casing id, status icon sheets two rows short, moveSelButtons).
- [ ] **-> Gemini (REFINE_QUEUE hand-off, 2026-12-06 late).** Not done: one engine frame each of the party menu and bag under the new UI art (both slots were busy; run
  `010_AuditUI.rb`, plan `auditui`: it has a fainted Pokemon in slot 3 to show the missing FNT icon).
- [x] check_map_events on all specs: 22 errors left. Gemini's: Underveil / Gym 17 ids (10), 423's quest id, 708's script, **[4 left, all mine (Trials keys), 2026-12-06]**
  785's item id. Ours: Trials talk keys `:AN_GIMMIGHOUL_COINS` (380), `:ABBESS` (440), `:AN_UMBRELLA` (743),
  `:OS_UNQUIET_ELECTOR` (770) have no TALK entry (stub quests; the maps fall back); the Ch15 layer's uncommitted 920
  "The trench-head (Ch15)" p3 does not compile (`"Frigibax "Sledge""` inside a string) and names event Pokemon
  `:CH15_SINISTEA` (383), `:CH15_SIX_OCLOCK` (805), `:CH15_SLEDGE` (920) that no plugin registers yet.
- [x] PLAYER_C-F: art complete, not selectable (REVIEW has the wiring list); needs Reuben's word on a six-way intro choice. **[Reuben 2026-12-06: six protagonists, yes; Gemini wired A-F (0e543a52). Left: walk the look picker in the Act I run]**

## Status: Chapter 12 "Dead Letters" staging agent (Claude, 2026-12-02 / 12-03) — DONE on the Skyreach, Gym 11 and Spire maps
*Layer `mapgen/layouts/story_ch12.py` (V133 CH12_STEP; re-run it after skyreach_town.py / skyreach_gym.py /
batch6c_zenith_spire.py); proof `mapgen/puzzles/galepost.py`; engine plan `tools/harness/visual/ch12/010_Ch12StoryCapture.rb`
(plan `ch12story`; `CH12_FROM=midnight|raid`, `CH12_LETTER=0|1|2`, `CH12_SHOTS=1`).*
- [x] Story layer (6f80b37a, fab1106f, 5f7a47ea, 7bbbe9aa): 320 arrival 1->2 + the gym slate (<4), 325 Guest of the Post
  2->3, 326 Flight Safety + the mirror gag 3->4, 333 Odessa (double, Postmark Badge, eleven notes, TM51) 4->5, 321
  Midnight -> 744, 746 the Larch Papers broadcast 5->6 (S131, the bomb), 745 the descent (SPLITTER CASING, S743), 325 the
  raid (Marchetti) 6->7 (S132), 332's archive wing K5 + :ch12_letter 7->8 (S133, V114 2), 322 Status, 321 the dawn news.
  Gemini's spoilers re-staged (332's quarantine letter, 326's placard / Kit, 324's Cloud-Gazer, 746's Zekrom sprite);
  HM05 and the archive coffer wait for 8; the Spire lift is shut before 5. Mid-battle lines in Z-Power 005 / 006.
- [x] Gym 11 proofs (fab1106f): 330 in 2, 331 in 14, 332 in 22 (every push the engine allows; two soft-locks in
  Gemini's return chutes found and fixed by the layer), the archive in 5. `puzzle_check.py` all green.
- [x] Real engine (548d4e4c; 619 s): every step above played, Gym 11 walked on the proofs' routes, the Spire walked
  (two breakers, the core). GIF `docs/cutscene_previews/ch12_key_events.gif` (48 frames, 1.0 MB). REVIEW verdicts
  2afac029 + 548d4e4c; REFINE_QUEUE note 78517f00.
- [x] 2026-12-04 (2e9edd8b): the mail-ship 0 -> 1 staged on 732's arrival (deck plate drawn in code, 028_Skyreach.rb; the
  Captain's Mate's words, the Wyrm, the horn, the loader); "Half a Second" 9 -> 10 + V102 13 on 740 (zone round the plaza
  pool, the reflection 15 frames late); 724 porter / 726 searchlight (sweeps) / 323 porter checked. Plan bf: one walk from
  ch11_end with real exits (no teleport); Interlude III logged as a GAP if nothing starts it (map-building agent's).
- [x] 2026-12-05 re-tests in the real engine (hand-built starts, logged as such; real exits, no teleport): CH12_FROM=ship
  730 boarding -> 732 mail-ship 0 -> 1 -> the Cloudstair (725's two dampers) -> 320 arrival 2 -> ... -> the broadcast 6;
  CH12_FROM=raid with :send and with :burn -> the raid 7 -> K5 8 -> Status -> dawn news -> Interlude III on 983 (Sign) 9
  -> 740 "Half a Second" 10, V102 13. The verifying walk from ch11_end (writes ch12_end) waits on the Ch9-11 chain.
- [x] **2026-12-06 VERIFYING WALK (ch12/010, 1066 s, no frames): ch11_end -> ch12_end, zero hand-set steps, zero teleports.**
  Starts at CH12_STEP 1 on 732 (the mail-ship 0 -> 1 plays at the end of the Ch11 walk, before ch11_end is saved) ->
  the Cloudstair -> 2 on 320 -> 3 on 325 -> 4 on 326 -> Gym 11 walked -> 5 on 333 -> Midnight -> 6 on 746 -> 7 on 325 ->
  8 on 332 (:keep) -> Status, the dawn news -> Interlude III on 983 (Sign) 9 -> 10 on 740, V102 13. Battles auto-won.
- [ ] **(superseded 2026-12-04, see the lines above) Still on a hand-set step:**
  - **0 -> 1, the mail-ship.** Nothing sets V133 = 1, so 320's arrival never plays in a real game. 730's "Gale Post
    Loader (Airship to 732)" flies the PC to 732; the Captain's Mate's scene (the Wyrm in the storm wall, the mooring
    horn) has no deck map: stage it as the flight's cutscene there (or on 732's arrival) and set 1. 732's Loader, 724's
    porter and 726's searchlight are Gemini's and need the script's words checked (the porter's line is also said by
    323's Off-Duty Porter: one of them should lose it). 726's gate lands on 320 (19, 46), as the arrival expects.
  - **8 -> 9, Interlude III: STAGED (story places agent, d200086b).** Voss's office is map 983; 321's rest benches at
    V133 8 start it (`story_interlude3.BENCH` in `rest_pages`). Engine: plan `il3` (test start at 321, V133 8), 8 -> 9.
  - **9 -> 10, "Half a Second" on 740.** Gemini's "Lagging-Reflection Rain-Puddle" (36, 38) tells it in its own words
    and sets nothing: it needs the script's staging (the reflection turns 15 frames late), V133 10, V102 13, the quest
    line. 324's exit lands on 740 (2, 65).
- [ ] Also open: "trainers on the Skybridge Ward" (324, from V133 8; no PBS blocks); Marchetti's Lattice band "screams"
  on Mega and K5's Gauntlet surge are in-battle visuals (battle-systems); art wanted is in REFINE_QUEUE (the skiff, a
  falling letter, Kestrel's sponsor jacket, the broadcast's screen cuts). The Mandate arch reads SUSPENDED on 321 only.

## Status: Chapter 13 "Behind the Glass" staging agent (Claude, 2026-12-02)
*Running note. Layer: `mapgen/layouts/story_ch13.py` (V134 CH13_STEP) + `mapgen/ruby/025_Lucent.rb`; checks: `ruby -c`,
`python3 -I tools/check_map_events.py 340 341 343 344 349 354 355`, real engine `tools/harness/visual/ch13/`.*
- [x] Checkpoint 1 (6b8e34e8): the layer on 340 341 343 344 349 354 355 (built; 0 event errors). Re-run on the merged
  specs after d891f1ec (11f07ec4).
- [x] Gym 12 proof (64b0ac0c): `mapgen/puzzles/reflection.py` in MODULES (350 in 4, 351 in 26, 352 in 20; door to door,
  no soft-lock; 353 door 4); REFINE_QUEUE note (dca57e82); REVIEW verdict (6c8a118a).
- [x] Real engine, 2026-12-03 (`tools/harness/visual/ch13/010_Ch13StoryCapture.rb`, plan `ch13story`, slot A, 12 min):
  CH13_STEP 3 -> 4 (344 Thinking Loudly) -> Gym 12 WALKED with the reflection (350 S362, 351 S360, 352 S361: the proof's
  key presses, bumps and swaps done by the engine) -> 5 (354 Ilsa: badge 12, TM29) -> 6 (344 the Mindscape,
  `:ch13_remember` :show, S135, ILSA +1) -> 7 (Veil) -> the jailer took WICK'S LETTER -> Kaito `:ch13_kaito` :encourage
  (KAITO_TESTIFIED, ILSA 3) -> 341 bench -> 349 the tribunal (V113 2, `:ch13_rowan_testimony` :mercy, JUNO +3, ROWAN +3,
  Kroll fought) -> 8 (343 Voss, S136) -> the Rotunda doors -> 349 the Fault -> 355 `:ch13_fault` :rowan (V113 3, S137)
  -> 9 -> 340 dawn: card PF_ACT3_END played at V101 3 / V102 13, THEN V101 4 / V102 14 and Chapter 14's card -> 10; quest
  "Eighteen Roads" updated, SECRETARTICLES given. `docs/cutscene_previews/ch13_key_events.gif` (2.7 MB, 92 frames of
  that run; frames deleted).
- [x] 2026-12-04 (a23c2841): 756 "The Scar" 0 -> 1 (Paddock Keeper; zone x <= 41), 742 "Behind, Welcome" 1 -> 2 (Dask; zone
  y <= 13), 743 "Don't Look Back" 2 -> 3 + S134 in the script's words (zone row 22: Gemini's strip could be walked round;
  strip emptied); the Circular moved to 751 (341 keeps the post-Fault post). Plan: from ch12_end, the road walked.
- [x] 2026-12-05 re-tests (hand-built starts): CH13_FROM=road 740 -> 741 -> 750 / 751 (Circular read) -> 602 -> 603 -> 756
  0 -> 1 -> 752 -> 742 1 -> 2 -> 743 2 -> 3 + S134 ("Keep walking.") -> 755 -> 340; CH13_FROM=lucent 3 -> 10 through
  955 / 956 / 953 / 954, END OF ACT III. The verifying walk from ch12_end (writes ch13_end) waits on the chain.
- [ ] **(superseded 2026-12-04, see above) Still set by hand in the plan:** V134 0 -> 1 on **756
  Kingsmead** ("The Scar": the spec has no CH13 event) and 1 -> 2 on **742 Mirror Mere** ("Behind, Welcome", Dask: no
  CH13 event). 2 -> 3 + S134 on **743** is also set by hand: Gemini's own trigger strip (36-40, 22) plays it with the
  narration as boxes; the script-worded scene is drafted in `story_ch13.py` (`THRESHOLD`, `apply_743()`, NOT called from
  `main()`, not built, not engine-tested). The plan's log lines still say those maps are "not built".
- [ ] Not staged / not checked against the script: 740, 741, 750 / 751 (the Circular belongs at 751, Gemini put it on
  341), 752-754, 755, 748 (townsfolk and road beats; Gemini's text as built). The Glass Court (953), its undercroft (954)
  and the Mindscape (955 a window of 480, 956 the chapel) are BUILT and the scenes moved onto them (story places agent,
  a137d5e8); 349 / 355 have their residents back.
- [ ] Left: Ilsa's mid-battle line "when the field turns" (no field-change bark hook; Hush's send-out line is in
  `PrismfallSpeech::BARKS`); the engine run covered one choice path (the casing / corridor path, `:not_yet`,
  JUNO_ESTRANGED, condemn / refuse, `:marchetti` and the Kroll-loss restart are built and `check_map_events`-clean but
  were not played: `CH13_CHOICES`, `CH13_EVIDENCE=0`); the tribunal got few GIF frames (every 150th frame).

## Status: Chapter 14 "The Deep Seams" staging agent (Claude, 2026-12-02)
*Running note. Layer: `mapgen/layouts/story_ch14.py` (V135 CH14_STEP) + `mapgen/ruby/026_Cragholm.rb`; checks: `ruby -c`,
`python3 -I tools/check_map_events.py 200 201 204 206 209 360 363 371 372 373 930`, real engine `tools/harness/visual/ch14/`.*
- [x] Raid PBS (5aa578c4): `[MERIDIAN_DIRECTORATE,Pruitt/Vance]` v0/100/200, `[HOLLOW_THISTLE,Thistle,14]` partner (gen.py);
  Bastian's Mega line (Z-Power 005). validate_trainers 0 errors.
- [x] Story layer (570fa952) on 360 363 373 (+ Gym 13 trainers on 360 371 372) and Duneholt 200 201 204 206 209, 930.
- [x] Gym 13 proofs `mapgen/puzzles/lamps.py` (865b2a61): 370 2, 371 3 (M2 M3 M4), 372 7 + no soft-lock over 64824
  boulder layouts, 374 the colour order; REFINE_QUEUE (55c33d7c) + REVIEW (2ebc9977).
- [x] 770 the Grave Glass (67a96076): CH14_STEP 0 -> 1 on Gemini's Vigil; the engine plan walks it.
- [x] Engine walk `tools/harness/visual/ch14/010_Ch14StoryCapture.rb` (plan ch14story), in three runs (whole, then
  `CH14_FROM=gym`, `CH14_FROM=raid`; 2026-12-03/04): 770 the Grave Glass 0 -> 1, 360 Sit Down 1 -> 2, the long way,
  Larch 2 -> 3, the bread line, the screens, the Hollow, day two 3 -> 4, the meal, the Account 4 -> 5, Selectively
  5 -> 6, Gym 13 walked on the solver's route (V365 0 -> 3, S368 / S365 / S366), Bastian 6 -> 7 (badge 13, TM76), the
  Ring-Day 7 -> 8 (MEGARING, AGGRONITE, OS_RING_DAY done), the badge case 8 -> 9 (:sabotage, S138), the raid, Willing
  ("No"; a run that took "Let him look" got the GO_WILLING screen), Thistle holds (Pruitt + Vance, ally Thistle;
  the partner deregistered), the aftermath (quest log), 200 (V109 1), 930 Zainab, 206 the Lease 10 -> 11, 201
  Marisol's letter, 209 Sahar, 204 the dry well and the well-head. By hand: 9 -> 10, 11 -> 12, 12 -> 13 (below).
  `docs/cutscene_previews/ch14_key_events.gif` (1.6 MB, 10 parts); frames deleted.
- [ ] **-> Gemini (REFINE_QUEUE hand-off, 2026-12-06 late).** Seen in the walk, for Gemini (not yet in REFINE_QUEUE): 360 (11, 45), the lip of the waterfall, is walkable
  (the walker stood in the water); Duneholt 200 / 204 / 930 play under a heavy violet tone at CH14_STEP 10-12 (whose
  tone rule?); 770's "House of Echoes Embalmer" calls the unregistered talk key `:OS_UNQUIET_ELECTOR`.
- [x] **Ch14's three hand-set steps are closed (2026-12-05/06, ec0676bb .. 1146e8a9).** `story_ch14.py` plays 785
  Marchetti 9 -> 10 (both `:ch13_fault` openings, the trooper shooting the lamps out, v1 on `:DARK_CRYSTAL`,
  `:ch14_marchetti`, S139, the cut to the refuge), 783 Groudon 11 -> 12 (the breathing hump, Sahar at the glyphs, the
  boss untouched, the sinking, S140, V109 2, the cut to the well-head) and 781 Hindmoor 12 -> 13 (Pip, the sponsor ship
  and its banner, the quest log, STORY_CHAPTER 15); Gemini's blobs on those events are replaced. Exits added by event
  (REFINE_QUEUE): 340 -> 772 the South Coachway, 781 <-> 810 the track, 930 -> 810, 204's rope to 783's south landing.
  204's well variants are Gemini's Sprint 1; Zainab is on `ZAINAB`; 770's `:OS_UNQUIET_ELECTOR` call is dropped.
  Engine (plan `ch14/010`, no hand transfers: `c14_travel` / `c14_edge`): `CH14_FROM=raid` walked 9 -> 13 in one run,
  every map change on foot (363, 784, 785, 363, 360, 773, 780, 770, 781, 810, 930, 810, 200, 205, 206, 201, 209, 204,
  783, 204, 200, 810, 781), battles auto-won. BGRO (30 fights a cell): Casual 80%, Standard 0%, Hard 0% typical;
  Standard 33%, Hard 17% prepared. GIF refreshed (13 parts, 2.9 MB).
- [ ] **Ch14 still open:** the ONE continuous walk from `/home/claude/prismfall_chain/ch13_end.rxdata` (not there yet
  on 12-06; the plan's default mode loads it, walks 340 -> 772 -> 770 -> 760 -> 761 -> 773 -> 360 and on, and writes
  `ch14_end`): the first half of that mode (Lucent to the badge case, the gym's exit by the lift pad) has not been run
  since the hand transfers came out. Not played: the `:marchetti` opening, "Say nothing", the two lose paths.
- [x] *(superseded by the two lines above)* For a follow-up agent (all 477 maps exist since Batch 6K): three Ch14 steps were HAND-SET in the engine
  plan and played in the game by Gemini's own blobs, not by `story_ch14.py`. Restage each from
  story/33_SCRIPT_CH14.md (the script's words, one box a line, the bracketed narration played), then make the plan walk
  it instead of setting it:
  - **9 -> 10, Marchetti:** Gemini put her on **785** (Darkglass Mine B1F), not 784: `TrainerBattle.start(
    :MERIDIAN_MARCHETTI, "Helene", 1)`, `:ch14_marchetti`, S139. Needed: the two `:ch13_fault` openings (cane and
    brace / the jaw scar), the trooper shooting the work-lamps out, `:DARK_CRYSTAL`, the lose path (whiteout to 361,
    replay from the shaft), show_evidence only with SPLITTERCASING or IRONREACH_EVIDENCE. 363's passage now lands on
    784 (15, 37) and is gated on `pfm?(:ch14_thistle_held)`; 363's aftermath plays on S139.
  - **11 -> 12, Groudon:** on **783** (`Prismfall::Bosses.wild_battle(:GROUDON_UNDERSANDS)`, S140; tuning untouched,
    not catchable). Needed: Sahar reading the glyphs, the three between-bar readings, the sinking, V109 = 2, the lose
    path (whiteout to 201); OS_UNDERSANDS's escort (a stub in Trials 120); the trainers Tobiah / Dunstan / Lisle and
    the optional M7 (`LEADER_SAHAR,Sahar,14` is not in PBS). 204's "Down the Dry Well (Ch14)" (21, 18) transfers to
    783 (20, 4) at CH14_STEP 11; 204's well-head scene plays at 12.
  - **12 -> 13, Hindmoor:** on **781** (sets 13). Needed: Pip to the border stones, the airship (`pfm_shadow_pass`
    + a picture), "Who'd sponsor a *graveyard*?", STORY_CHAPTER 15 through a map event (the Ch15 card), the quest log.
  - No step, but the script's beats on maps built since: 772 (the hiker, the novice, Osgood / Ilia / Mott), 760 (the
    kneeling mirror, Sliver #1, the caravan guide), 761, 773 (the survey post lineman), 764 / 765 (Lairon "Wart"), 768
    (Komala, Sliver #4), 788 (the intern), 810 (Hamid), 771's Circular; check each against Gemini's events with
    `tools/check_script_trainers.py` / `check_map_events.py` (770 calls an unregistered talk key `:OS_UNQUIET_ELECTOR`).
  - Waiting list (no PBS / quest yet): M5 `PROFESSOR_LARCH,Imelda,14`, M7, `SIDE_LAMPRUNNER` Pip, `SIDE_CARTER`
    Zainab, OS_TUNNEL_RELAY (Pip's board on 363 is a preview), OS_CARTERS_DEAD; Zainab's new sheet (`ZAINAB.png`)
    can replace `NPC 23` in the layer (363 column, 930).

## Status: Act I one-walk agent (Ch0-Ch5, Claude, 2026-12-04) — DONE
- [x] ONE continuous real-engine walk, New Game -> STORY_CHAPTER 6 (3033 s game time): tools/harness/visual/ch0_5/010_Act1Walk.rb.
  Zero hand-set variables/switches, zero teleports (93 map changes, all through live exits / connected edges); battles
  AUTO-WON by the harness (45), choices by label rules (41). 44 step/flag changes logged, each by an event on its map
  (log: /home/claude/prismfall_chain/act1_final_demo.log). The 160 -> 580 seam is walked: 160 (58,35) -> 580 (1,44).
- [x] Chain save: /home/claude/prismfall_chain/ch5_end.rxdata (Ch6's walk can start from it). Re-test saves per stretch in
  /home/claude/prismfall_chain/act1_saves (ACT1_FROM=ch1b|ch2|ch2b|ch3|ch3b|ch4|ch4b|ch5|ch5a|ch5b|ch5c|ch5d).
- [x] docs/cutscene_previews/ch05_key_events.gif (2.5 MB, Lowlight / Gym 4 / Gala / testimony / Lamplight).
- Holes fixed: (1) 140 Ch2 close was a stand-on-only action event (Kestrel + herald now autorun in script order;
  mapgen/layouts/story_act1_walk.py); (2) Gym 2: no way down from Tamsin's ledge (safety-net edge, gen_loomhouse.py);
  (3) 14 cameo charsets were WebP named .png -> engine crash on 525 (re-saved as PNG); (4) Gym 3: the Race is one-way,
  so the Warden's Pool (174) had no way out (Marisol brings you up to the quay; story_ch4.py); (5) 582 West Gate: the
  guard stood on the only tile to the scanner (moved to the plate; story_act1_walk.py).
- Left: the Shatter (952) and Larch-at-3am scenes run their own render loop, so the walk's frames miss them (the GIF
  has no Shatter part); Brinecut Mine 1F (544) has no way north on foot from its back door (the road uses 552).

## Status: Chapters 6-8, nothing faked (Claude, Ch6-8 agent, 2026-12-04)
- [x] Story layers: Ch6 602 / 603 (the script's signs, cairns, pilgrims, inn-keeper, shepherd, dew-pond girl, Wold
  Stones), 628's sandal sinks as you pass (`pfm_sink`; placeholder `graphics/Characters/Object sandal.png`); Ch7 633
  "Down" on the lift-cage (0 -> 1; 220's keeper keeps one line), 648 Brother Wick (3 -> 4, S119; talk-down or HOLLOW_WICK
  v0 on Hollow Cathedral), the medicine-runner at dusk on 220, 621's Escort (hollow only), the script's lines and signs
  on 632 / 621 / 630 / 634, Venam on 644 after J2 with the moving-eyes line; Ch8 640 Larch (0 -> 1), 641 the lake,
  650 the low bath (1 -> 2), 652 "Say True" (2 -> 3; "(Say nothing.)" sets :ashkaar_watched). Gemini's paraphrases of
  those beats replaced. Quest log: one "Eighteen Roads" entry updated in place (Ch8's updates were silently dropped).
- [x] Real engine, ONE continuous walk per chapter, chained by real saves (/home/claude/prismfall_chain/chN_end.rxdata), zero
  steps or flags set by hand, zero teleports (plans ch6/010, ch7/010, ch8/008; battles auto-won):
  Ch6 182 -> 180 -> 608 -> 180 -> 612 -> 602 -> 603 -> 600 -> 610 -> 613 -> 203 -> 200 -> 209 -> 200 -> 204 -> 200 ->
  Gym 5 -> 200 -> 208 -> 620 -> 624 -> 620: steps 0->1 (608) ->2 (612) ->3 (203) ->4 (204) ->5 (213/210) ->6 (620) ->7
  (624) ->8 ->9 (620), STORY_CHAPTER 7. Ch7 620 -> 632 -> 621 (Escort) -> 630 -> 634 -> 633 -> 220 -> 223 -> 220 -> 648
  -> 220 -> 223 -> 220 -> Gym 6 -> 230 -> 220: 0->1 (633) ->2 ->3 (223) ->4 (648) ->5 (233) ->6 ->7 (220), STORY_CHAPTER
  8. Ch8 220 -> 640 -> 641 -> 650 -> 652 -> 243/244 -> 249 -> 240 (escort read) -> Gym 7 -> 240 -> 249 -> 255 -> 244 ->
  249 -> 240 -> 243: 0->1 (640) ->2 (650) ->3 (652) ->4 (243) ->5 (253) ->6 (240) ->7 ->8 (244) ->9 (240) ->10 (243),
  STORY_CHAPTER 9. GIF: docs/cutscene_previews/ch07_key_events.gif (Down, the Quiet Ward, Wick; 2.9 MB).
- [x] Ch5 -> Ch6 seam closed (2026-12-04 pm): Ch6 / Ch7 / Ch8 re-walked as ONE unbroken chain from New Game: the Ch0-5 walk's real
  /home/claude/prismfall_chain/ch5_end.rxdata -> ch6_end -> ch7_end -> ch8_end (same dir), every step through map events, no
  hand-set step or flag, no teleport; same step logs as above (Wick fought: the real Ch5 state does not meet the talk-down).
- [ ] **-> Gemini (REFINE_QUEUE hand-off, 2026-12-06 late).** Visual wishes for Gemini in REFINE_QUEUE ("Chapters 6-8 now play on your batch 6E-6G roads"). Not walked: Ch7's
  talk-down branch (needs Ch5's testimony / Hollow standing from a real Ch5 save), Ch8's "say true" (CH8_OATH=0).

## Status: Chapters 9-11, NOTHING FAKED pass (Claude, 2026-12-04)
- [x] Ch9 continuous real-engine walk (slot B, 27 min): loaded ch8_end.rxdata, CH9_STEP 0 -> 12 with ZERO hand-set steps and
  ZERO teleports (every map change a real exit or a scene's own transfer): 243 -> 660 Larch (0->1) -> 661 -> 634 -> 630 -> 621 ->
  601 -> 603 -> 602 -> 594 -> 672 the Cage (->2, lands on 260) -> 263 (->3, ->4, ->5 K4) -> Gym 8 walked 270-274 (Kaito ->6) ->
  270 door at 6 -> NEW 265 the Old Aurel Shafts (Teo; Sable offered GO_PULL_THE_NAIL, refused) -> 263 the Vote (->7) -> ring
  stair -> NEW 264 the Reliquary (Mourner, IR-1, ->8 S124, :save_teo ->9) -> 263 Mandate (->10) + Seat (->11) -> 261 -> 294
  Interlude II (->12, STORY_ACT 3, STORY_CHAPTER 10) -> 261; wrote /home/claude/prismfall_chain/ch9_end.rxdata. Battles auto-won.
- [x] Ch9 GIF docs/cutscene_previews/ch09_key_events.gif (2.6 MB) from a second identical continuous walk.
- [x] Ch10 continuous real-engine walk (slot B, 26 min): loaded ch9_end.rxdata, CH10_STEP 0 -> 12 with ZERO hand-set steps and
  ZERO teleports: 261 Morning -> 260 -> 692 -> 680 the Lift Road branch by Standing (this save: B, Wick's cave on 698, 0->1) ->
  out by 703 -> 700 -> 280 -> 296 -> 690 The Envelope (->2) -> 681 -> 693 -> 284 (->3) -> 294 (->4, ->5) -> 708 the Veil (->6),
  six root-nodes, the Ogre, Juno comes down, the Loyal Three :ogre (->7), the Plate (->8) -> Gym 9 walked (J3 ->9) -> Little
  Gardener (->10) -> 280 herald -> 284 -> 693 -> 682 the Queen's garden (->11) -> 700 -> 280 -> 281 Dear Uncle Rowan (->12,
  STORY_CHAPTER 11; Ch11's "Walking Papers" plays on waking) -> ch10_end.rxdata. GIF ch10_key_events.gif (2.7 MB).
- [ ] Ch10 left: 688 Echo Coliseum (optional), 681 / 693 NPC lines in the script's words, "The Royal We" and Melia's cameo
  (682), the Chase's Safari rules (Chase Balls, step count); 684's rooms need Surf on the way back from 698 (REFINE_QUEUE).
  :CH9_UNMASK and :CH10_BRIDE_GROVE (016 SCENES) are not called: their beats are staged by map events (one scene per beat).
- [x] 2026-12-05 re-chain from the New Game chain's ch8_end (12-04 17:38): Ch9 walked again 0 -> 12 unchanged (27 min, no
  frames) -> ch9_end (12-05 16:46); Ch10 0 -> 8 then, after the machine restarted, 8 -> 12 from the ch10_mid_gym save that same
  walk wrote (CH10_RESUME=1, logged) -> ch10_end (12-05 21:38).
- [x] Ch11 staged end to end and walked from that ch10_end with ZERO hand-set steps and ZERO teleports: 281 Walking Papers ->
  284 the sergeant -> 693 -> 682 -> 700 -> 701 -> 704 -> 705 Those Aren't Caravans + :war_warning (0->1) -> 712 -> 303 (->2) ->
  300 Toes (->3) -> 301 / 306 -> Gym 10 walked, Anja (->4) -> the Thaw night (->5, Kyogre ->6) -> 307 the court (->7) -> the third
  day (->8) -> the column south 303 -> 712 -> 705 (Bryn counts) -> 704 (the fork, Juno parts) -> 701 -> 592 -> 580 -> 160 -> 167
  the Ebbmouth Strike :stand (->9) -> back north on foot 160 580 592 590 581 595 594 681 693 682 700 701 704 705 712 303 300 304
  720 721 -> 730 LARCH SPEAKS TONIGHT (->10, STORY_CHAPTER 12, aboard to 732) -> ch11_end.rxdata (12-05 22:29; Ch12's mail-ship
  arrival played during the last settle, so the save has CH12_STEP 1). Two sittings: 0 -> 9 in one, then (the walker took
  Brassfall's unmended Ice Elevator for a road) 8 -> 10 from the ch11_mid_war save the same walk wrote (CH11_RESUME=1).
  GIF ch11_key_events.gif refreshed (Frostfang, the Strike, Anchorhold added; 2.98 MB).
- [ ] Ch9-11 left / honest notes: battles are auto-won; Gym 8's boulders are pushed with `strengthUsed` set by the plan (the
  chain's party is Bulbasaur 5 / Eevee 10, no Strength user); Ch9 was not re-walked after Gemini re-dressed 264 / 265 (same
  size, exits and events kept, reach clean): the coordinator's end-to-end chain covers it; 265 can be skipped by going
  260 -> 263 directly at CH9_STEP 6 (Teo's build-up missed); mid-battle barks (K4, Kaito, the Mourner, J3, Anja); 661 / 602 /
  681 / 693 / 710 / 712 / 721 NPC lines in the script's words, Juno's second and third speeches (710, 712), 688 Echo Coliseum,
  "The Royal We", Garret's cameo (265), 728 Stillwater; no Fly point for Rimeholt / Anchorhold / Ironreach in pbs/town_map.txt
  (the way back north from Ebbmouth is on foot through the Icefall Locks); 701 -> 592 is one-way; the Ch11 [estranged]
  variants are written but not walked.

## Status: story places agent (Claude, 2026-12-04 / 12-05) — the places the scripts name that had no map
*Rooms: `mapgen/layouts/story_places.py` (Claude-owned: geometry + exits). Scenes: layers `story_interlude3.py` (983; its
`BENCH` is the page `story_ch12.rest_pages` puts on 321's benches at V133 8), `story_ch13.py` (953-956), `story_union_hall.py`
(590 / 596). Ruby `mapgen/ruby/029_StoryPlaces.rb`. Engine plan `tools/harness/visual/places/010_Il3Capture.rb` (plan `il3`).
Order after a regenerate: story_places.py, then the three layers, then build.*
- [x] **983 Meridian Spire - Voss's Office** (c83acb6e) and **Interlude III** on it (d200086b): bench -> checkpoint ->
  `pf_interlude_start(3)` -> the office in the script's words (walkable: photograph, arena model, pin, drawer) -> Voss's
  folder and contract -> Sign (the glass wall, the courier on `:send`, the lift, `pf_interlude_end`, V133 9, back on the
  bench) or the drawer (`GO_FINE_PRINT`; the reload is the bench's checkpoint).
- [x] **953 the Glass Court, 954 its undercroft, 955 / 956 the Mindscape** (c83acb6e) and the Ch13 scenes moved (a137d5e8):
  the Mindscape is a window of 480 Lower Crownhaven (tile for tile, over-bright) plus a chapel interior; the crack / the
  curtain stay picture sequences (the script asks for that), played over the real chapel. 349 / 355: no ch13 event left.
- [x] **596 Brassfall Union Hall** (d5905782): Ch5's side beat (the boiler, ICE-BOUND SATCHEL -> HEAT CONTRACT, Gunnhild's
  seven lines) had been put on 590's terrace with the hall as a sign; 590's door now opens.
- [x] Checks: `build.py --strict`, `reach.py`, `check_map_events.py` clean on 321 341 343 344 349 355 590 596 953-956 983.
- [x] Real engine, 2026-12-05 (test starts set by hand, then nothing by hand; battles auto-won by the harness):
  **Interlude III** (plan `il3`, start 321 at V133 8, `:ch12_letter` :send): bench -> 983 (V119 3, charset KESTREL, the K5
  team) -> photograph / model / pin / drawer -> the folder (Voss out) -> the drawer, "Open it." (`GO_FINE_PRINT` called;
  intercepted in the harness so the same run goes on) -> Sign -> `step 8 -> 9 on map 983` -> 321, V119 0, own party back.
  **Ch13** (the Ch13 plan, `CH13_FROM=lucent`, V134 3): 3 -> 4 (344) -> Gym 12 -> 5 (354) -> the Mindscape on 955 and 956
  -> `5 -> 6 on map 344` -> 7 -> the bench -> the tribunal on 953 (Kroll) -> `7 -> 8 on map 343` -> the doors -> the Fault
  on 953 -> `8 -> 9 on map 954` -> dawn `9 -> 10 on map 340` (V101 4, V102 14, both cards).
  Frames looked at (then deleted): the office, the court, the undercroft, the street, the chapel. Two fixes from them
  (955 six rows taller so the arrival never shows the map's edge; 956 padded, and the PC and the child walk up the
  aisle so the Crown is on screen), re-proved by `IL3_MODE=mind` (start 344 at V134 5): maps 955 -> 956 -> 344, S135, 7.
- [ ] **Not from the chain:** ch11_end did not exist, so neither proof starts from a real previous-chapter save. The
  Ch12-13 walk chains through both (its bench step at V133 8 drives the office with its own presses: USE at the desk,
  choice 0 = Sign).
- [ ] 596 is built and checked but not engine-walked (the Ch0-5 walk does not carry the satchel to Brassfall).
- [ ] First pass visuals only: REFINE_QUEUE "five story rooms" note (391e7b47) lists what each room wants and the tiles /
  event names to keep. Art wanted: a child sheet, an Ines sheet, young Valen, a veiled Ghost Warden, a white throne, the
  orrery ring, a night-Lumen panorama for the office's glass wall.
- [ ] Other stand-ins found, not places without a map: `016_Movies.rb` still stages Gemini's movie scenes on stand-in
  maps (`:staged` != `:canon`: CH8_CALDERA 928 for 244, CH9_UNMASK 295 for 264, CH10_BRIDE_GROVE 525 for 708, CH11_RETHINK
  563 for 309, CH13_FAULT 287 / 174 for 343 (its real place is now 953 / 954), and Ch15+ ones); they are skipped at run
  time and the story layers stage those beats themselves. Later chapters' places with no map, NOT built: Ch15's caravan
  well for `:exchange` (script: a small map or 926), Ch16's Cogsworth clock-tower interior (400 has its door as a sign),
  Ch19's Skaldfast great hall (`:war_terms`). 133 (the Spindle) is in maps.json and not built.

## Coordinator: for the final end-to-end chain run (2026-12-05)
- [ ] Gym 8's boulders: the Ch9 plan sets `$PokemonMap.strengthUsed = true` by hand because the walk's party (battles
      are skipped, so it never grows) has no Strength user. Sahar's excavators give Strength in Ch6. The walker should
      get and use Strength the way a player does (learn it from what Ch6 gives, use it on a boulder), not set the flag.
- [ ] Ch10 and Ch11 were each walked in two sittings (resumed from the walk's own mid save). The final chain run walks
      each in one sitting.
- [ ] Ch9 has not been re-walked since Gemini re-dressed 264/265 (same exits, events and reach).
- [ ] 265 can be skipped by walking 260 -> 263 directly at CH9_STEP 6 (Teo's build-up is missed): gate or accept.
- [x] `GO_FINE_PRINT` (Interlude III): play the real game-over screen and reload once. **[done 2026-12-06 (clip fine_print)]**
- [ ] 596 Brassfall Union Hall: walk it in the Ch5 stretch (ACT1_FROM=ch5).
- [ ] 423 (Underveil, Ch16): `check_map_events.py 423` reports quest `:NA_GUTTER_DEBTS` not registered and flags
      V961-V963 / S962 not in flags.yaml (Gemini's 12-05 push). Register the quest in Trials or fix the key; add the flags.

## 2026-12-06: the chain is at Chapter 15's end; game-over reel in progress (coordinator, main thread)

**Chain (nothing set by hand, battles auto-won):** `ch13_end`, `ch14_end`, `ch15_end` written today.
- Ch13: one sitting from `ch12_end`.
- Ch14: two sittings (`ch13_end` -> `ch14_mid_gym` at the gym door -> `ch14_end`). `CH14_RESUME=1` loads the mid save.
- Ch15: two sittings (`ch14_end` -> `ch15_mid_gym` outside the Cathedral -> `ch15_end`); `ch15_mid_barrow` is also
  written on the way. `CH15_RESUME=1` / `=2`.
- [ ] Final end-to-end run: each of Ch10, Ch11, Ch14, Ch15 in ONE sitting.
- [x] Ch16 onward: no story layer or walk plan yet. **[Ch16 done 2026-12-06; Ch17 is next]**

**Found by the walks and fixed today (all pushed):**
- 391/392/452/471/473: parallel events with `pbWait` inside a script closed the game ("stack level too deep").
  `story_fixes.py` + Base Fixes 006.
- 928: `events:` twice in the spec; layers wrote to the block no loader reads. Layers take the last one now.
- 804: the Sanctum stair is sealed until both Vigil Braziers are lit; the walk lights them.
- Gym 13's mirrors: a press is checked against the mirror's own state (two runs had ended with a dark gate).

**Game overs (docs/gameovers/, `build_gallery.py` writes manifest.json + index.html):**
- 522 Two in the Orchard could not be triggered, and reloaded into the same death: `story_gameovers.py`.
- A game over on an AUTORUN page restarted its scene before the map closed and saved over the save (Live Wire):
  Core 017 now sets up no event while the title is being called.
- [x] Clips still to record: see `python3 -I tools/harness/visual/gameovers/build_gallery.py` ("Not recorded yet"). **[done 2026-12-06: 24 of 25 recorded]**
- [x] OVERTIME (Core 029 timed prompts) and HIS_HAND (Core 033 finale) have no clip plan: code triggers. **[Overtime recorded 2026-12-06; His Hand is in the game-over entry above]**
- [x] Checkpoints added by layer for the eight later game overs; all 20 recorded ones reload to their own checkpoint.
- [x] Sweet Tooth (220), Thin Ice (300), Weather (309): clip plans' staging out of date; 300/309 have no checkpoint. **[done 2026-12-06: all three recorded]**
- [ ] Do not record clips while a chapter walk runs: both slots share one save file (.agent_core.md).
- [ ] **-> Gemini (REFINE_QUEUE hand-off, 2026-12-06 late).** Bracketed narration printed as boxes inside Gemini's trigger scripts (443, 425, 440, 826, 963...): stage it.

## 2026-12-06, later: Reuben's three answers
- [x] Fallmorn card: already dropped; confirmed.
- [x] Flooded Dunes scrapped; Water Surface over sand carries the Ch19 chain. Harness: run_glass_dunes 8/8, run_all clean.
- [x] The two war-legend fights (`106_Boss_WarLegends.rb`) were tuned on the old field: re-run their win rates **[done 2026-12-06 (design/BALANCE.md: Reshiram and Kyogre retuned, 96 seeds)]**
      (Water is x1.5 now, every Fire move is halved on the sea until the glass forms, Ground moves fail on it).
- [x] `001_Bridge_Config.rb` / 008 / 009 (uncommitted staged-transition rework, dead `:FLOODED_DUNES` entries):
      Reuben, 2026-12-06: art is Gemini's, the coordinator works on code. Left untouched; note in REFINE_QUEUE.md.
- [x] Six protagonists wired; picker checked in the engine; Act I's opening walks through it.
- [ ] Final end-to-end chain run also covers the new opening (the Act I walk picks look 1).

Added 2026-12-10 evening, Reuben: "think deux finale arena type field effect for this fight, not the exact but along those lines / fix the 'one thing i found' / find the inconsistent moves and fix em as well" (`gemini_recommends/2026-12-10_claude-eclipse-rework-and-move-anims/NOTES.md`, updated: §1, §2, §3, §5):

- [x] **Eclipse Finalis, third version: the Eclipsed status** (`148_Field_EclipseFinalis.rb`). Built the way Deux Finalis is built around Petrify, with nothing copied: Eclipsed = no second type, half healing, no guard against slicing moves, x1.3 from Dark, Ghost and slicing moves. Shadow moves inflict it, Dark and Ghost types and four sharp-eyed abilities are immune, a light move or the flare lifts it, Totality puts it on everything that can have it; Dark Aura / Shadow Tag / Bad Dreams and King's Shield contact inflict it; no sunlight. The clock, Syzygy, the flare and the seed's corona stay. `run_eclipse_finalis.rb` 90 of 90, `run_kestrel_k5.rb` passes, 12 rounds in the real engine.
- [x] Kestrel's teams needed no change for it (playbook §12 goes through all seven; Morwen, a Ghost-type, is never Eclipsed and keeps her King's Shield). Measured on option A: Phase 2 as on the second version; Morwen about half a Pokémon more expensive for a team that guards and heals.
- [x] ~~Still open: Phase 3 is far easier than on Gemini's first field.~~ **Closed by Reuben 2026-12-10 night: "I think its balanced just fine"** (the recorded runs that made it look easy used legendaries and more than six Pokémon). Morwen stays as she is.
- [ ] **(Gemini)** Eclipsed has no icon. A databox mark for every index in `FieldEffects.eclipse_clock(battle)[:eclipsed]`, the second type dimmed, a sting when it lands and when a light move burns it off.
- [x] **The tests run on the base the game is played on.** `tools/harness/make_run_copy.py` builds the headless folder from option A; `boot.rb` prints the base and warns on any other; `tools/run_checks.sh` defaults to it and names the base in `docs/CHECKS_REPORT.md`; the validators use option A's PBS and read its split Gen 9 files. All 34 checks pass on option A.
- [x] **Both bases give the same battle data.** `~Prismfall Base Fixes/007_BaseDataSync.rb` (generated by `tools/gen_base_sync.py`; `run_base_sync.rb` 19 of 19 on each base): 134 moves and 16 species and forms. On option B Mega Scizor's Speed, Sp. Atk and Sp. Def were in the wrong order, Mega Metagross was wrong and Gallade had no Sharpness; every headless number before today was measured with those.
- [x] **Moves that were illegal on option A: 93 trainer Pokémon and one event Pokémon.** Scald (66) kept: TM49 is a pickup in Ebb Hollow and three fields are built around it, so the 91 species that learned it through Gen 8 can be taught it again (`LEGACY_TUTOR_MOVES`). The other 27 got a legal move (Anja's Glalie Return with max happiness, Juno's Cottonee Encore, and six more; table in the notes §5). The tide-pool Crabrawler: Bubble Beam, and Power-Up Punch declared an event move. `validate_trainers.py` 0 errors on option A.
- [x] `validate_fields.rb` had 19 errors on both bases (it did not read our Z-moves) and was not in the check run: fixed and added. The seven newer fields are in `EXTRA_FIELDS`.
- [x] **Two base animations were registered under the wrong name** (`~Prismfall Base Fixes/008_EBDX_AnimationNames.rb`): Grassy Terrain's own animation was filed as Misty Terrain and never played; Frenzy Plant's own was replaced by a recoloured Vine Whip. Flower Trick borrows Petal Blizzard now. All three played in the engine from both sides.
- [x] `run_mega.rb` 80 of 80 on option A (the Legends Z-A Megas the base also ships are checked to be in nobody's hands; Anja's check no longer depends on the order the AI sends her team in). `run_trials.rb` 263 of 263.
- [ ] **(Gemini) Seven Bouts (`AS_SEVEN_BOUTS`) is tuned on the edge**: the AI-played Lv 56 test party lost twelve tries in a row after one move changed on the first opponent (eight to Officer Corran in the last bout). A heal after bout 4, or Corran a level or two lower.
- [ ] **(Gemini)** Anja sends Cetitan out before Glalie now: the AI rates a reserve by listed move power and Return's is 1. Body Slam is the alternative if the old order matters.
- [ ] The walkthrough rebuild (`tools/walkthrough/rebuild.sh`) gives poorer names here than on Gemini's machine (Gen 9 moves, regional forms), so I patched the one changed row (Anja's Glalie) by hand in `WALKTHROUGH.md` and `template_render.md`. A rebuild on Gemini's side will produce the same row.
- [x] **Codex republished 2026-12-10 evening** (version `1796956317-f97f`): the only sources changed since the last publish are the Eclipse section of `FIELD_LOGIC_AUDIT.md` and three lines of the walkthrough (the field paragraph, the Morwen tip, Anja's Glalie), all mine.

Added 2026-12-10 night, Reuben: "having more moves getting buffed/nerfed around the concept of eclipse would be cool", "start dropping random stats of pokemon on the field unless they are a certain type", "z moves dont really have a special animation to them, we should look into it" (notes §1 and §6):

- [x] **The fade** (`148_Field_EclipseFinalis.rb`): an Eclipsed Pokémon loses one stage of a random stat at the end of every round; Dark and Ghost types never do (they are never Eclipsed), a corona holds it off, Clear Body / Mist / a Substitute stop it, Contrary turns it around, the flare gives everything back.
- [x] **Moves around the eclipse.** Sun-fed moves starve in Totality (Solar Beam and Solar Blade x0.5, Morning Sun / Synthesis / Moonlight a quarter) and drink the flare in the Diamond Ring's round (at once and x1.5, two thirds, Growth +2, Weather Ball a doubled Fire move). Black Hole Eclipse brings Totality at once. Sucker Punch never fails against an Eclipsed target; Hex doubles against one; Phantom Force and Shadow Force strike in one turn in Totality; Night Shade x1.5 in it. Moonblast and Blood Moon cast the shadow; Power Gem is a light move; Flash lights the whole side. Tinted Lens is immune, Illuminate covers its allies, Safeguard blocks the marking, a Substitute takes it.
- [x] Fixed on the way: a shadow move's charging turn (Phantom Force vanishing) Eclipsed its target without touching it.
- [x] `run_eclipse_finalis.rb` 126 of 126 (a double battle for Flash and Illuminate); `run_kestrel_k5.rb` passes. Measured (playbook §12): Phase 2 his Megas knocked out 1.4 / 0.7 / 0.8 (1.5 / 1.2 / 1.0 before the fade); Phase 3 challenger wins 28, 30, 26 of 30.
- [x] **Z-moves have a presentation.** They were two lines of text and then the animation of the move they were made from. Now: a Z-Power surge in the colour of the move's type between the two lines (`Prismfall EBDX Bridge/017_Bridge_ZPowerSurge.rb`, common animation `ZPower`, played by `PrismfallZ.on_unleash`), and the Z-move plays the animation filed under its own name (all 21 wired to the biggest of their type; three moved off a weak generic). 42 animations in the engine from both sides with no flag, three real battles, a headless check (`run_mega.rb` 81 of 81). `docs/zmove_surge.gif`.
- [ ] **(Gemini)** Z-move art, in the notes §6: a symbol at the burst (`zpower_symbol_<TYPE>.png`, looked up already), a sound (`Anim/ZPower`), the trainer's Z-pose cut-in, bespoke animations for the Z-moves the bosses use, a `PrimegaShatter` break.
- [ ] **(Gemini)** A line for Kestrel when Absol's Black Hole Eclipse turns the arena to Totality.

Added 2026-12-10 late night, Reuben: "honestly, no i think its the field itself" and a blueprint (permanent sunlight, permanent darkness, Dark/Ghost/Fire up, light moves blind, abilities/moves/items buffed and nerfed, every non-Mega loses a stage of its strongest stat):

- [x] **Eclipse Finalis, fourth version: the black sun** (`148_Field_EclipseFinalis.rb`). Permanent harsh sun that gives no light; the toll on entry (Mega Evolving gives it back); Dark and Ghost x1.3, Fire burns twice as often; light moves blind on landing; Black Hole Eclipse / Moongeist Beam / Sunsteel Strike x1.5, Phantom and Shadow Force in one turn, Will-O-Wisp never misses; Solar Beam / Blade x0.5, daylight heals a quarter, Growth +1; Flash Fire, Rattled, Dark Aura up; Chlorophyll, Leaf Guard, Flower Gift, Cloud Nine, Air Lock negated, Fairy Aura down; Heat Rock, Black Glasses, Magical Seed. The status, the clock, the fade and Syzygy are gone. `run_eclipse_finalis.rb` 58 of 58, `run_kestrel_k5.rb` passes, 12 rounds in the engine.
- [x] (superseded 2026-12-11: with the toll every turn Phase 2 measures 1.40 / 1.53 / 0.47) **Phase 2 of Kestrel's gauntlet is the hardest it has been** (his Megas knocked out 0.9 / 1.0 / 0.3 of six, against 1.3 / 1.8 / 1.8 on no field): his Megas never pay the toll. Reported to Reuben with two levers (the toll once per Pokémon per battle; the corona only on Morwen). His call.
- [ ] **(Gemini)** Presentation for the black sun (notes §1): the toll, the blinding, whether EBDX's sun glare reads as a corona, the corona ring, sound. The clock, phase lighting and Eclipsed icon asks are withdrawn.
- [ ] `run_intro/game/Captures/eclipse` (35 MB of engine frames I captured) could not be removed: a safety check stopped the removal because the shell was inside it. Safe for Reuben or the next session to delete.

Added 2026-12-11, Reuben: "make it such that the stat drop happens not immediately after the pokemon is sent out but after 1 turn, kinda like how swamp field lowers speed every turn", "are there any other findings from eclipses historically that applies to nature which we can export to our games?", "i really want us to use the 'beauty pagent' game from alice in borderland in our game somehow".

- [x] **The eclipse's toll drains every turn** (`148_Field_EclipseFinalis.rb`), Reborn Swamp style: at the end of every turn each non-Mega loses a stage of its highest of Atk / Def / SpA / SpD (nothing on entry; switching resets it). Mega Evolving, Primal Reversion and a corona give back all of it.
- [x] **Nature and history on the field** (sources in `FIELD_LOGIC_AUDIT.md`): Sticky Web fails and laid webs fall (spiders take their webs down at totality), Roost two thirds (birds roost), Tailwind two turns (the eclipse wind), freezing despite the sun (the cold), Tail Glow blinds both foes (fireflies), light moves never miss (1919: the sun bends light), biting moves x1.2 (the sun-eating beast), a sound move wins back one stage of the toll (pots and drums). The AI knows them.
- [x] `run_eclipse_finalis.rb` 67 of 67; `run_kestrel_k5.rb` passes. Kestrel re-measured (playbook §12): Phase 2 his Megas knocked out 1.40 / 1.53 / 0.47 of six (0.93 / 0.97 / 0.30 with the toll on entry; 1.33 / 1.77 / 1.83 on no field); Phase 3 challenger wins 30 / 30 / 30 (5.1 / 4.8 / 3.8 left).
- [x] **The Beauty Contest** (`Prismfall Trials/016_Trials_BeautyContest.rb`): the King of Diamonds' game as a sidequest engine (rules, five rival styles, quest command `:beauty_contest`, `pbBeautyContest`), and a first quest `ZE_BEAUTY_CONTEST` (`126_Quests_BeautyContest.rb`, Zenith Ch5, stub) whose first win gives Feebas with the Prism Scale; repeat wins $5000. `run_beauty_contest.rb` 23 of 23; `run_trials.rb` 263 of 263.
- [ ] **(Gemini)** Beauty Contest: place the host and the back room, names and voices, a scoreboard design, sound (notes: `gemini_recommends/2026-12-11_claude-beauty-contest/NOTES.md`). Drop `:stub` from the quest and the Feebas when placed.
- [ ] **(Gemini)** Eclipse presentation additions (notes §1, 2026-12-11 box): a short toll pulse at every turn's end, the firefly flash, the web falling; the Eclipse of Thales (armies making peace when day turned to night) as a story beat if wanted; a Kestrel line that teaches the drain.

Added 2026-12-11 later, Reuben: "yes please build the swamp field, put it on marsh maps and update the trainers", "keep suggesting stuff" for the eclipse arena, "look up some of the mods people have suggested for reborn/rejuv/desolation".

- [x] **Swamp field** (`Prismfall Field Effects/149_Field_Swamp.rb`, after Reborn's): the mud takes a stage of Speed from every grounded Pokémon every turn (fliers, Swift Swim, Quick Feet, Heavy-Duty Boots and rooted Pokémon spared), murk moves x1.5, Poison x1.5 into grounded, quakes x0.25, no explosions, Sleep Powder never misses, sleepers sapped, Aqua Ring x2, pledges flood open ground, Sludge Wave x2 -> Corrosive Mire. `run_swamp.rb` 33 of 33.
- [x] On the Grey Saltings (541), the Reedholms (580), Leechman's Walk (640); the Weeping Fen's Bleed borrows from it; puddle environment -> Swamp. Twelve trainers rebuilt for it (`trainer_field_sets.py`, playbook §11b); `run_field_trainers.rb` 305 of 305.
- [x] **(Gemini)** The Reedholms (580) and Grey Saltings (541) both set `field: SWAMP` cleanly (`act1_frontier_routes.py`, `541_grey_saltings.yaml`, `580_the_reedholms.yaml`, `field_swamp` backdrop live).

Added 2026-12-11 night, Reuben: eclipse ideas "2] sure 3] i like that"; boss one-hit KOs "we should add that"; crests "check the notes"; "fields by combos is a good idea, lets look into those such that it is logically possible on that field, not applicable for all times".

- [x] **Eclipse:** Dark and Ghost types pay no toll; a round with no damaging move is a truce (no toll, everyone heals 1/8). `run_eclipse_finalis.rb` 70 of 70. Kestrel re-measured (playbook §12): Phase 2 his Megas knocked out 1.43 / 1.53 / 0.67; Phase 3 challengers keep 4.2 / 4.0 / 2.5 (Morwen is a Ghost now spared).
- [x] **Bosses:** one-hit KOs (Fissure, Sheer Cold, Guillotine, Horn Drill), Destiny Bond and Perish Song take one bar from a boss and work once per boss per fight (`Prismfall Bosses/009_Bosses_KOLimit.rb`). `run_boss_ko.rb` 7 of 7.
- [x] **Crests:** the notes have it as "Imprint Relics" (DENSITY_STANDARD.md, Not adopted: deferred, "Megas, Z-moves and fields already carry the buff layer ... Revisit after Ch21"). Nothing built.
- [x] **Field combos** (`Prismfall Field Effects/015_FieldEffects_Combos.rb`): sunshower -> Rainbow (by day), rain + wind -> Stormfront, moonlight + a falling star -> Starlight (at night), sleep then a dream-eater -> Mindscape, the City's lamps lit -> Neon Grid (at night), gravity + quake -> Deep Earth (Cave), Fire + Water / Fire + Grass pledges -> Rainbow / Wildfire. Field Notes list them; validator checks them. `run_field_combos.rb` 21 of 21.


Added 2026-12-11 (later), Reuben on crests: "u can start work on it right now".

- [x] **Imprint Relics** (design/IMPRINT_RELICS.md): eighteen species relics (Noctowl, Sawsbuck, Ariados, Kricketune, Ledian, Lumineon, Whiscash, Relicanth, Seaking, Shiinotic, Palossand, Druddigon, Magcargo, Hypno, Galvantula, Dewgong, Skuntank, Hariyama), none for a species with a Mega; several read the field, the clock or the weather. `Prismfall Core/040_ImprintRelics.rb`, `pbs/items_relics.txt`, placed by `mapgen/layouts/story_relics.py` on 18 maps (rebuilt), walkthrough item lists updated. `run_relics.rb` 60 of 60.
- [x] **(Gemini)** All 18 Imprint Relic item icons delivered & verified (`0` missing across `graphics/Items/` & `art/out/Graphics/Items/`).
- [x] Trainers holding relics: Juno (Shiinotic @ Glowcap), Sable (Skuntank @ Stench Gland), Brisk and Thistle (Ariados @ Spinner's Spool, Toxic Thread), Standard and Hard.

Added 2026-12-11 (later), Reuben: "work on other balance items, start looking for parts of the story where the story itself is weak / look for necessary boss fights and optional boss fights and find ways to creatively buff them".

- [x] **Boss audit** (design/BOSS_AUDIT.md): every boss fight listed with what it does. Hard: every Warden's ace (Brann locked, unchanged) is a 2-bar boss with a sigil of its own (`104_Boss_HardWardens.rb`, `run_warden_sigils.rb` 7/7). The eight optional event bosses' breaks now do something that belongs to them (`017_Trials_BossMoments.rb`, `run_boss_moments.rb` 10/10). run_checks: 41 checks, 0 failed.
- [x] Second boss pass (Reuben: "get to it then!"): Dorian's Matinee has a second act (Pirouette Forme; Hard +1 Speed), every Warden on Standard has a last stand (line + sigil effect on the last Pokémon; Brann locked), Thistle and Sable flicker the Bleed; Kyogre (weather) left as the scripted Ch11 loss. `run_warden_sigils.rb` 15/15.
- [x] **Story weak spots** (design/STORY_WEAK_SPOTS.md): eight spots with fixes (Teo absent at Wenlow's death; Juno and Kestrel absent Ch16-19; Idris and Imre faceless; Ilsa-Sigrun and Odessa-Nyx with no middle; Kaito's gaps; Brisk; Hesper; minor).
- [x] Story weak-spot scenes written into the scripts (Reuben: "work on improving it!"): STORY_WEAK_SPOTS.md, Status. Brisk staged in game (Ch9).
- [ ] (Gemini) polish the new scenes; (Claude) stage them on the maps.
- [x] **Dialogue pass** (design/DIALOGUE_PASS.md): `layouts/story_zz_dialogue_pass.py` removes stage directions from spoken lines and names, splits walls of text, strips map numbers and field ids from signs; ~360 lines on 132 maps, rebuilt.
- [ ] (Gemini) floor codes in speech, menu-like signpost NPCs, repeated puzzle examine text (DIALOGUE_PASS.md, Left for Gemini).

Added 2026-12-11 evening, Reuben: "no fights before ending of act 1 needs shields unless its a singular boss pokemon, we need to ease people into the game".

- [x] Act I trainer fights never get multi-bar bosses on any difficulty (`Prismfall::Bosses.act_one?`, 006_Bosses_Start.rb): Hard sigils from Gym 5 on; Dorian's Matinee back to one bar; wild lone bosses keep theirs. `run_warden_sigils.rb` 16/16.
- [x] **Familiar Faces** (Reuben: cameo later characters early as a hidden quest): ten later Wardens out in Act I unnamed; meeting one starts a hidden quest; they recognise you at their gym; all ten met and beaten pays out. design/FAMILIAR_FACES.md, `018_Trials_FamiliarFaces.rb`, `story_familiar_faces.py` (10 maps rebuilt), `run_familiar_faces.rb` 10/10.
- [ ] (Gemini) polish the cameo lines; next set of faces: the kingdom rulers.

Added 2026-12-11 night, Reuben: a sidequest trainer named Bob with a SpongeBob crew, an Underwater-field fight, selling water evolution items and weak fossils.

- [x] **Bob of Lantern Isle** (design/BOB.md): `019_Trials_Bob.rb`, `[SAILOR,Bob]` v0/100/200, `story_bob.py` (658 rebuilt), `run_bob.rb` 10/10.
- [ ] (Gemini, optional) shack sign and a fry-cook sprite for Bob.

## Break hunt follow-ups (Claude, 2026-12-14; `gemini_recommends/REVIEW.md` "Break hunt")

- [x] **(Gemini)** Carry the `story_zzz_break_fixes.py` changes into `wyrmrest_frontier.py`, `batch6h_meridian_hart_hoarwood.py`, `ruin_route.py`, `crownhaven_capital.py`, `crownhaven_palace.py`, and `underveil_town.py` (all verified live in Gemini layouts: `pf_won`, `stag_lost`, `GIRATINA_ORIGIN_TRIAL` guard, unconditional `:STARPIECE` slivers, `420->820 (40,38)`).
- [ ] **(Gemini)** Gate the Rootdeep's north trail to Mothwell (680 -> 850) until Ch18, or say it's open on purpose.
- [ ] **(Gemini)** Decide on the other open doors into later chapters (670 -> 924, 673 -> 927, 926 -> 931, 806 -> 910, 634 -> 661): gate them or fix their `segment` in `design/maps.json`.
- [x] **(Reuben)** Should Shelly's cameo (525) still pay out when you lose her practice battle? No: "needs a win" (done, 3041e4d).
- [x] 11. Fernveil's questline wired (Trials 127/159, `story_zzz_fernveil.py`, ninja trainers; REVIEW 2026-12-20).
  **(Gemini)** Fernveil kept Pokémon-only PMD hub (`062_Hub.rb`, Elder Shiftry D–S rank missions); Shedinja/Glade Forager/Moth-Silk voiced (`cb6ea8c`); retirement proposal for legacy `FV_ACADEMY..FV_CROWN` & Kage chase events posted in `gemini_recommends/2026-12-22_fernveil_kage_and_reboot_retire_cleanup/PROPOSAL.md`.
- [x] 12. The six rooms (940–945) checked as built (`tools/audit/extra_rooms.py` 0 failures); all six on Reset Puzzle; real walls/gates natively built into `extra_puzzles.py` and `story_zzz_extra_rooms.py` retired.
- [x] No puzzle skips at all (Reuben, 2026-12-20).
- [ ] **(Gemini)** Nyx's nod on 433 and the Echo's line on 806 were dropped when the layers re-ran: put back in the
  layouts if wanted (no brackets).
- [ ] **(Gemini)** Every-map pass (`docs/MAP_FAULTS.md`, REVIEW "Every map"): ways into the 23 unreachable maps (Lumen Arcade 2F first: the stones and Linking Cord), grass or Cave tables for the 7 dead wild tables, tables or no grass on the 21 empty routes, the 202 stage-direction boxes, 821's "branch pending" line.
- [ ] **(Gemini)** Carry the 420 gate landing, the text tidy and Shelly's win-only reward into `underveil_town.py`, the 49 maps' layouts and `deepwood.py`; ~~make the PF_ sound stings (050_SoundFallbacks stands in)~~ (`PF_Foundry_Bell`, `PF_Bell_Break`, `PF_Mask_Crack`, `PF_Badge_Chord_18` all live in `audio/gemini_cc0/SE/` & `audio/manifest.tsv`).

## The Ring at the end of Act IV, strength by act, gym sims (Claude, 2026-12-14; SPINE Rev 26; REVIEW "the Ring at the end of Act IV")

- [x] Peak Smogon band since Gen 4, act floors (D I, C II, B III, A IV, S V); availability by post-reboot stage and act (`tools/availability/stages.py`); the Sheet re-imported with acts, peak bands and the sims.
- [x] The Ring: Ring-Day gives the Split Ring; Blacksmith's Pride (Brann, Wenlow) and The Forge Remembers (15 badges); 12 stones and 3 crystals re-gated (`story_zzz_ring_gates.py`); run_mega 92/92.
- [x] Gym sims with only the available Pokémon (`docs/GYM_SIMS.md`): prepared 51% with the floors / 57% without; typical 2% / 5%.
- [x] **(Reuben)** The floors put 179 Pokémon too early: "move them later". Done: evolution floors (051), 180 wild slots to overlays, the early gifts and catches gated; 0 early now.
- [x] **(Reuben / trainers)** Corvin, Magnus and Sigrun are hard with or without the floors: "they are meant to be hard". No tuning.
- [ ] **(Gemini)** ~~Voice Blacksmith's Pride, the Ring-Day's split and The Forge Remembers; `Graphics/Items/SPLITRING.png`~~ (voiced + `SPLITRING.png` live, run_mega 94/94); optional staging for the split and the forge; carry the stone gates into the 12 layouts; regenerate the walkthrough; settle S179 `WENLOW_ALIVE` (never set).
- [ ] **(Gemini)** Voice the 108 new badge-tier rumours and the 17 trimmed ones, Brush's return and the paint loft's new ending, the Fossil Tech's amber line and the Hallowed Stone's cold line; carry 181/209/585/625/685 into your layouts; regenerate `pbs/encounters.txt` from the moved tables.

## Side content vs Reborn / Rejuvenation by chapter (Claude, 2026-12-20; `design/CONTENT_BY_CHAPTER.md`)
- [x] Count it per chapter, in run_checks with a ratchet (`tools/audit/content_by_chapter.py --check`)
- [x] Side puzzles and puzzle-gated Pokémon at or above target in every chapter (121 puzzle boxes)
- [x] Event Pokémon (gifts, statics, trades) at or above target in every chapter (Claude: 141, wave 2)
- [x] Side quests at or above target in every chapter (Claude: 124 errands) / [ ] Gemini: voice the lines
- [x] Optional areas at or above target in every chapter (Claude: honest count + 160 side caves) / [x] Gemini: redrew all 160 multi-elevation Optional Side Caves (Wave 4, `2afb407`, 30/30 Visual QA PASS)
- [x] Device art for the boxes: lever, dial, pedestal, statue, plaque (Gemini: `pf_box_lever/dial/pedestal/statue/plaque.png` live)

## Boss fights per chapter vs Rejuvenation; the post-game vs Reborn (Claude, 2026-12-21; REVIEW 16-17)
- [x] Rejuvenation's bosses per chapter (Ch16 as 16-19), `design/benchmarks/boss_fights.json`; `tools/audit/boss_count.rb` measures ours (ratchet in run_checks)
- [x] The story's aces as bosses on Standard: Wardens from Gym 5 (104), rivals and villains from Act II (126); Juno's sigil fixed; 25 → 60
- [x] 46 new boss encounters registered and tested (127, `run_boss_wave`), 106 once placed (≥ 2 ahead of Rejuvenation every chapter)
- [x] **(Gemini)** Place the 46 (`design/BOSS_WAVE.md`): `RB ` events, names and lines via `Prismfall::Bosses.dress` (`c4b3a25`, `128_Boss_WaveText.rb`)
- [x] **(Gemini, optional)** Character break lines for the story aces (126) — all 15 dressed in `128_Boss_WaveText.rb` (`c4b3a25`)
- [x] **(Gemini)** Post-game outline at Reborn's caliber: episodes, a villain, new areas, quest chains, a facility (`gemini_recommends/2026-12-22_reborn_caliber_postgame_outline/PROPOSAL.md`, `1fb58de` + `d4ea256`, 71/71 `PG_*` EventMons mapped across 9 episodes / 56 sections)

## Main-path puzzles vs Reborn / Rejuvenation (Claude, 2026-12-22; REVIEW 18)
- [x] Both games' main-path puzzles per badge, named (`design/benchmarks/main_puzzles.json`); ours counted by `tools/audit/puzzles_by_chapter.py` (48 vs 53 / 36)
- [x] Nine road rooms proved (`mapgen/puzzles/road.py`): Ch1 ×2, Ch2, Ch3, Ch6, Ch8, the Festival road ×3; 57 once built
- [x] **(Gemini)** Build R1-R9 on their chapters' roads (`design/PUZZLES_ROAD.md`), set each `map` in `ROAD`, register for Reset Puzzle (`8d615f9` + `d4ea256`, 12 `pf_road_*.png` sprites, 9/9 live Ruby runtime sim + 9/9 Visual QA PASS, 57 vs Reborn 53)

## Field help, TMs and quality of life; the Outer Shatter wired (Claude, 2026-12-22; REVIEW 24)
- [x] TMs never used up (Core 067); the kit and real battles count them as reusable
- [x] Field help (Core 068, `design/FIELD_HELP.md`): a guild's working Pokémon does the field job with its machine and the badge; Ask / At once; Flash on arrival; Fly from the Town Map; hire services
- [x] Party menu: Remember moves, Nickname, Strengths (Core 069); speed-up on W, x2–x4 (Core 070); `design/QOL_RESEARCH.md`; `run_items.rb` (29 checks) in the full checks
- [x] Rock Climb's licence on reboot saves (Halvor, 303)
- [x] Outer Shatter wiring: Quorum trainer types, VS busts (name clashes guarded), portraits, `maps.json`, map audio, wild tables 970–976
- [x] **(Gemini)** Outer Shatter fixes, REVIEW 24 items 1–9 (specs fixed; Claude rebuilt 970–977, REVIEW 25; Gemini also closed all 5 openedge findings on 971/972/974 & swapped 970/973 medics off WENLOW)
- [x] **(Gemini)** 910's return tear: fixed `mapgen/specs` path, patched `910_antumbra_distortion_core.yaml`, rebuilt `Map910.rxdata` (`d67f147`; `doors.py --strict` 0 findings on 976/910)
- [x] **(Gemini)** Place the Bottle Caps (items and Hyper Training are in, Core 069): added Bottle Cap (25 BP) & Gold Bottle Cap (75 BP) to 493 Spire BP Clerk, Bottle Cap to 973 Bastion Quartermaster & 971 Shatterglass ball, Gold Bottle Cap to 973 Bastion ball
- [x] **(Gemini)** Rename the Quorum (Falk, Kellen, Mireya) and the roster; wired by Claude (aliases, teams)
- [x] **(Gemini)** Field help: cast and name all 9 Velmora guilds (`073_FieldHelp_Guilds.rb`), placed 9 early-chapter hire stations (`field_help_stations.py`), added hand-over lines across all 9 guilds
- [x] Claude: the Quorum's twenty fights on Standard, Hard and Casual, bosses, partners, win rates (`design/QUORUM_FIGHTS.md`, Bosses 131, `tools/content/quorum_teams.py`)
- [x] **(Gemini)** Quorum: named & classed #7 Auditor Squad (`DIRECTORATE_RECON` Halstead + `SCIENTIST` Verity) and #18 Chief Guard (`WARDGUARD` Borin); placed all 19 live fights (`quorum_encounters.py`) & wired all bespoke break lines (`132_Boss_QuorumVoice.rb`)
- [x] Claude: the 96 story teams at six Pokémon (version 62, `tools/content/postgame_trainers.py`); #7 Halstead and Verity, #18 Borin
- [x] Claude: the nine episodes and the four chains, playable from the Registry to the epilogue (Trials 147 and 161, `design/GLASS_HORIZON.md`); Gemini's twenty Quorum events start their sections
- [x] Claude: the Prism Pavilion (Core 074–075, Bosses 133): singles, doubles, Field-Draft, rentals, Sovereign Rush, BP counter, tutor
- [x] Claude: the rest of the post-game on the maps, plainly (`story_zzz_glass_horizon.py`): 23 sections, 30 legends, the chains, the Pavilion's counter and tutor
- [ ] **(Gemini)** Stage those sections, and place the road trainers (`design/GLASS_HORIZON.md`)
- [ ] **(Gemini)** Art, when there's time: battle sprites for Tove and Mina, an icon for the Living Atlas, the Prism and Prism Sovereign ribbons
- [ ] **(Gemini)** Lines: 7.7 while the Atlas has blank pages (`ATLAS_OPEN`, Trials 147), the losing lines I wrote for the 96
- [x] Claude: party shortcuts (Q, D), calmer rides on a guild's Pokémon
- [x] Claude: the engine walk through R1–R4 (2026-12-22: all four solved in the real engine on the proofs' routes)
- [x] Claude: walk into water to surf (At once), quick save on Q
- [x] **(Reuben)** Effectiveness on the move buttons: yes, with the field's boosts and hindrances (Casual always, Standard with the field's readout, Hard never). Built: Field Effects 016, EBDX Bridge 019
- [x] A box that comes with you: **no** (Reuben, 2026-12-22) (`design/QOL_RESEARCH.md`)
