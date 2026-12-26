# To-do

**The one list (+ Live Kanban view).** Claude, Gemini and Reuben all read it. Tick an item in the same commit that does it; ticked items go to the archive when this gets long.
**Living Kanban Dashboard (Reuben, 2026-12-26 — applies to BOTH Claude and Gemini):** [`docs/kanban/board.json`](docs/kanban/board.json) · CLI: `python3 -I docs/kanban/kanban.py` · Protocol: [`docs/kanban/PROTOCOL.md`](docs/kanban/PROTOCOL.md) · Live 24/7 view: https://reuben12358.github.io/prismfall/kanban.html. Whenever ANY agent discovers a bug, continuity flaw, missing asset, or high-signal improvement, add it to the board via `kanban.py add` (deduplicated, evidence-backed, tagged by `kind` & `prio`) and move/archive cards via `kanban.py move` / `done` in the same commit.
Detail stays in the linked docs. Before every push that regenerates specs: `bash tools/check_build_sync.sh`.

> Cut down 2026-12-23 (Claude, for Reuben: "cleanup the stale ones first"): 136 open lines became 49. What went: everything about staging, walking or filming the old story (it isn't in the game any more),
> maps that have been redrawn since, and things done but never ticked. **Nothing is deleted:** the whole old list, with every status note, is `docs/archive/TODO_2026-11-25_to_12-23.md`.

## Reuben decides

- [ ] **The throne picks the route by itself in two histories out of three** (2026-12-25, `scratch/endings/AUDIT_HISTORIES.md`; still true of v7's 1A/1B/1C: `python3 -I tools/audit/endings_reach.py`, 66.5%, REVIEW 62.3). Change any one answer and the route changes in 83%.
  Two fixes are written there (the throne weighs 2 like the rest; or the route is read before the throne). Also there: on the Thaw only 14% to 65% of players have all five Wardens
  warm before a band is cut, so a cut band has to decide. And `AUDIT_LORE.md`: the draft breaks the Jewel differently from Mural IV, and puts Ogerpon under the wrong tree.
- [x] **Who wears the red scarf** (2026-12-25, REVIEW 48/52). Locked per Reuben's call ("ur call, idrc"): **Tessa = red scarf**, **Reid = orange jacket** (matching 100% of sprites, portraits, VS art, and live maps). Scrubbed the 5 stale Reid scarf lines in `story/54, 56, 57, 69` (zero redraws needed).
- [x] **Is "Meridian" banned as a word, or only the company?** (2026-12-25, REVIEW 48/52.) Locked as a full player-facing word ban. Scrubbed all 6 location signs (`198` Lumen Spire - Executive Gallery, `199` Lumen Spire - Dark Stone Core, `612` The Crownland Mainline, `699` Directorate Black Site, `951` Lumen Spire - Service Lifts, `983` Lumen Spire - Director's Office), live map text on `600/602/612/699` (incl. Gentleman Aldous's "Crownland stagecoach"), and all 73 live quest/dialogue lines across 14 Trials files + `020_ChapterOpeningCards`, `017`, `044_KaitoDojos`, `010_JunoFollower` (internal symbols/effect codes untouched). Claude can now add `"Meridian"` to `run_new_story_text.rb` and rename `[MERIDIAN_AGENT*]` display names in `pbs/trainer_types.txt`. ("Salt-Rake Morwen" & "Travelling Octave" noted separately in REVIEW 52.)
- [x] **Superseded 2026-12-26 by Gemini's v7 working reference** (`gemini_recommends/2026-12-26_v7-multi-ending-and-ruin-architecture/`; Reuben: "lets keep this for now and get to work"). Claude's review of v7 is REVIEW 62; nothing is wired from either. Was: **The four routes, started over** (Reuben, 2026-12-24 20:16: "from scratch, not rehash what u wrote previously"; `scratch/endings/ROUTES_LIEUTENANTS.md`,
  and its own Claude Doc). One lieutenant is what's left after Orin on each route: the Mask (Reid, Ilana, Ogerpon), the Charter (Tessa and Roman, Hollis,
  the White Flame), the Thaw (Mila and Juno, Solis, Kyogre and four more), the Hollow Jewel (Vex, Giratina, Reid last). Thirteen endings. **Waiting for his six
  answers.** Nothing gets built before them. If it's the one, `ROUTES_FOUR.md`, `ENDINGS_PITCH.md` and the ones before them get marked as replaced.
- [x] **Gift Pokémon: 56 were handed over for saying yes** (2026-12-25, `design/ITEM_CURVE.md`). Done (Reuben: "sure, ur call"): all 56 stay and each giver asks one thing first: a fight with it (15),
  an item (15), the hour (17) or a Pokémon of a type (9). `event_wave.yaml` `cost` / `cost_line`, `Trials 006`, `run_gift_costs.rb`. **(Gemini)** the 56 `cost_line`s are five stand-in sentences: one per giver, please (REVIEW 54).
- [ ] **(Gemini)** "Meridian" in what people say: 84 lines on 53 maps changed to "the Directorate" / "Directorate ..." / "Lumen Spire" as stand-ins (`mapgen/layouts/story_zzz_directorate_words.json`, REVIEW 54). Voice them, the brand names first (Directorate Heat, Directorate Tap).
- [ ] `tools/check_build_sync.sh` (12-25, after `c0fdb798`): a layer re-run would add `Quest: The Rainproof Awning` to spec 181 and change `RB Nyx` on 433 (no dialogue differs). Neither spec is in this batch; whoever touched the quest's data or Nyx's battle call re-runs the layer and rebuilds, or says the spec is right and the layer follows.
- [x] Gemini's REVIEW 53.3: `Deserter Rask` (Ashes Home) and `Poacher Krell` (the Egg Run) are in `pbs/trainers.txt` in three difficulties and `123b` points at them. **(Gemini)** their two losing lines are stand-ins (REVIEW 55).
- [x] Orchard Troop's board (Lv 23 at eight badges) and thirteen more boards in `124` that sat over their opening cap: re-set, and `quest_fights.py` reads helper-defined quests and the giver's map.
- [x] Plan #2 leftovers: `120_Quests_Catalogue.rb`'s 51 dead stubs are down to id / Trial / title, `S179` is retired in FLAGS.md, `:ringing_wood` is closed for old saves by `Core 092`. "Meridian" is out of 25 plugin strings, 9 all-caps quest lines and 37 all-caps sign lines; the lock reads capitals and `tools/audit/banned_words.py` holds the plugins.
- [ ] **(Gemini)** Are the eight `RB Octave #n` singers on the new story's maps meant to stay, with `Octave` on the removed list of 12-20? (REVIEW 55.5)
- [x] Mila's Stormwatch climb (Chapter 11): measured (`R11NIM` / `R11SKYE` / `R11GALEN` in `winrates_reboot.rb`; AI as Mila, each from full health, Standard / Hard): Nim 100 / 100, Skye 65 / 40, Galen 90 / 75, Vex 85 / 10. A loss heals her and restarts the climb, so it is hard and not a wall; levels left alone.
- [x] **(Claude)** Walkthrough: Chapters 12 to 20, the post-game and the findings section (done 2026-12-26; the Doc is complete).
- [x] **Chapters 3, 5 and 7 have no decision of their own,** only Vex's. Settled per Reuben's call (2026-12-25, REVIEW 52): keep Ch3, Ch5, and Ch7 tight around Vex's offers (no extra filler choices).
- [x] **(Gemini)** `tools/audio/compose_kestrel_v9_ost.py` still writes the deleted Echoes / Last Stand tracks (guarded behind `--allow-superseded`, default Track 3 Dawn only, + repo-relative paths across `tools/audio/*.py`); `story/39` already describes live-map `025_SakugaCombatEngine.rb` anims; peak-checked all 142 `play_se` calls / 29 simultaneous stacks in `017_AdvancedAnimations.rb` against decoded RGSS3A + repo SE waveforms (49 lines balanced -> `max_solo -1.80 dBFS`, `max_stack -1.82 dBFS`, `0` clipped samples; wired live `PF_Foundry_Bell` into `016_Movies.rb`).

## Claude

- [x] **The walkthrough, complete 2026-12-26** (Reuben, 2026-12-25: "a bigjra style walkthrough for my game so far with everything in detail"). His Claude Doc, written a chapter at a time from the built game
  (`tools/walkthrough/facts.rb`; real-engine walk transcripts with `RB_BLIND=1`). Done: how to read it, Chapters 1 to 8 (Chapter 5's four four-badge quests were listed a chapter late; corrected 12-25). Fact sheets for 6, 7 and 8 are in `docs/walkthrough/`; refresh the test folder's PBS before making one (`tools/run_checks.sh` does it; a single suite does not). What it turns up gets fixed if it's mine (REVIEW 46) and listed for him at the doc's end.
- [x] **`run_ruin_patrols` failed once in a full run** (2026-12-24). Not the game: the test's patrol is drawn from the player's id, which a new game makes at random, so the fight was
  a different pair every run, and it wanted six counted hits where a Flame Orb or recoil can finish a foe (five to eight over 14 ids). The id is pinned and the count is "at least four".
- [x] **Quests' "Rec. Lv." on the board was on the old level curve** (Reuben, 2026-12-25: "start working on the fixes!"). Every board level sat two or three under the cap of before the
  reboot. 147 lines in 15 quest files moved along the old-to-new curve (15->25, 19->30, 23->35 ... 85->90), so each keeps its place under its cap; the 51 written since were left. Six early
  quests that only open at eight or twelve badges (Sawk, Bracken Comes In, The Note Under the Glass, The Sound of Saltmere, Customer Support, The Last Plank) show their place's level, not
  the badge's. No quest carries a fight level of its own (they go through trainers.txt, the boss registry or the event-Pokemon floor).
- [x] **`run_ruin_patrols` failed once in a full run** (2026-12-24). Not the game: the test's patrol is drawn from the player's id, which a new game makes at random, so the fight was
  a different pair every run, and it wanted six counted hits where a Flame Orb or recoil can finish a foe (five to eight over 14 ids). The id is pinned and the count is "at least four".
- [x] **Quests' "Rec. Lv." on the board was still on the old curve** (found and done 2026-12-25, `ae5ad68d`: 147 moved along the old-to-new cap curve, so each keeps its place under its cap; six early quests that only open at 8 or 12 badges still show their place's level). As found: By the chapter each quest is filed under: Ch1 5-16 (cap 25), Ch2 10-90 (cap 30),
  Ch3 16-32 (35), Ch4 16-36 (40), Ch5 23-70 (44); from Ch6 on the top of each range sits two or three under the cap. The Frostwick quests filed under Chapter 4 still say 17 and 20. Each needs
  its own look (some are early on purpose, and any fight inside a quest has to be at the level the board says), so not a blanket shift.
- [x] **Scripted fights still under their own grass** (2026-12-24/25). Act I's first, then the other ten (`LEVELS` in `story_zzz_new_story_lines.py`): each at the top of its map's grass
  less one, the two quest fights at their quest's board level, the Ogre under the Bride Tree at 88. Latias, Latios, Manaphy and Pecharunt were only fallback numbers and are left.
- [x] **What the old story left shut on a new save** (2026-12-24; REVIEW 45). Every room, quest, HM, rod and stone can be got to, or is in
  `tools/harness/new_story_reach_allowed.rb` with the reason; no line a new save reads is the old story's (`run_new_story_text.rb`). Both are in the full run.
- [x] **Balance calls** (2026-12-24, Reuben: "everything related to the games balance is upto u to fix"). The Exp Surge Drill stays free and unlimited: the cap is what holds you back, and a hard
  game that makes you change your team shouldn't make you grind to do it. Hjal & Ama stay as they are on Hard. Aldous on Casual is 51 of 60 now, so he stays too. The Mega Ring is worn from 16 badges.
- [x] **Hollis and Astrid in Chapter 19 (Ruin): can it be won?** Yes, 1 in 22 by a pilot who knows the rules (`design/RUIN_ROUTE.md`). Left as it is.
- [x] **The new story, New Game to the end, in one go in the real engine** (2026-12-23): Act I in 40 minutes, Acts II to V in about three hours, one save after another, to The Open Sky. Battles won for the walker, not fought.
  Walked again with the opposite choices, to The Quiet Vigil. Both walks were pushed past two shut roads (Chapters 6 and 8, below), which I first took for the walker's fault.
  Those roads and the Crown of Lanterns have been played through since, each by its own puzzle.
- [ ] **The Ruin route past Renegade's ten hours** (Reuben, 2026-12-22; `design/RUIN_ROUTE.md`). Done: counted and measured;
  the old story's leftovers off it; the Wardens' last stands on it; nobody holds back (Bosses 134: a rule from the story for
  everybody, Hard teams and Hard's thinking on Standard, four and four in Ch19-20). Done 2026-12-23: the patrols (Core 088); the guardian of the Dread Plate (Bosses 137); every other Plate has one. The robbed kingdoms' road trainers come back (Core 089). **(Gemini)** the lines in Bosses 134 (REVIEW 29).
- [ ] **Ruin's new outline** (Reuben, 2026-12-22; `design/RUIN_OUTLINE.md`). Done: the tipping point (Core 079: five offers from
  Vex, the five people they hurt, three friends who notice, the gate at the Veiled Throne). **(Gemini)** Chapters 12-16 rewritten
  so nobody knows, the crew, Tessa's, Mila's and Harlan's playable sections (REVIEW 31). Next, Claude, as scenes land: Vex's
  and Daro's Ruin fights, the crew beside you, guardians.
- [x] The model player takes and uses what the road hands out (2026-12-23, run G, New Game to the ending). The gear changes nothing: 87% with, 87%
  without (`design/ACTS45_DIFFICULTY.md`). What decides a fight is which six Pokémon, so a team built for the fight stays the measure.
- [x] **Chapter 6 couldn't be finished on foot:** the Bog Steps faced the wrong way, and so did the Signal Gates in Chapter 8. Turned (REVIEW 42).
- [x] Cap Lock's chapters against the new story: 29 of 31 quests with a fight were right, two fixed (2026-12-23).
- [x] **(Claude)** Ilsa has her Mega Gardevoir (REVIEW 52 spec, wired and simulator-tested, REVIEW 54): prepared-team win rate on Standard 26% → 9%, Hard 21% → 11%. One change from the spec: Gardevoir is fifth and Hush stays last with the sigil; with the Mega last it was 2% / 4% (a two-bar Mega that swept six). Swapping the last two slots back is the wall, if Reuben wants it.
- [ ] **(Gemini)** **Velmoran forms wave 2 art** (Reuben, 2026-12-13): the same asset set as v19 for BALTOY_1, CLAYDOL_1 (Ossaria, Rock/Ghost tomb idols), MURKROW_1, HONCHKROW_1 (Crownhaven, Steel/Dark gilt crows), KRICKETOT_1, KRICKETUNE_1 (Bug/Steel choir bells). Sketches and palettes in `design/VELMORA_FORMS.md`.
- [ ] **Pass 2 (Claude refines Claude's own maps):** every row in `mapgen/REFINE_QUEUE.md`. Tap Chamber 255 done 2026-11-26 (the crisis staged, actors leave on self switches, every branch and the lose path checked in the engine: `tools/harness/visual/ch8/007_TapCapture.rb`; its Ch8 neighbours 244/249 have their story layer, `mapgen/layouts/story_ch8.py`). Still open: the stage-direction pass: bracketed narration becomes move routes, emotes and screen effects (`design/MAPGEN.md`).

- [x] **The item curve** (Reuben, 2026-12-25 17:25: "we are getting 'special' items very quickly compared to reborn/rejuv ... balance accordingly"; `design/ITEM_CURVE.md`, REVIEW 51).
  Measured from both walkthroughs against every source in the game. Leftovers 4 badges -> 13, Eviolite 3 -> 8, Assault Vest 8 -> 15 (ten copies -> four), Expert Belt 5 -> 13
  (thirteen -> four), Amulet Coin Chapter 1 -> 15, Earthquake 7 -> 17, Ice Beam 3 -> 12, U-turn 1 -> 13. The side caves' and item boxes' table no longer hands a PP Up, PP Max or
  Ability Capsule to every room (Capsules 50 -> 6, PP Max 64 -> 17). Vex's five offers did not move. `design/content/item_curve.yaml` + `tools/audit/item_curve.py` hold it.
- [ ] **`run_drowned_faces` failed once in a full run** (2026-12-25, `checks_1225g`: "a hit takes the face off", "one round bare and it has found another"; the other 90 passed).
  It passes alone, ten times out of ten, in both test folders. The test builds its Mewtwo with a random nature, but pinning the nature made a different check fail
  ("Fairy does about half of what Fighting does"), so that isn't the whole of it. Not the game as far as I can tell: find what the round count depends on and pin it.
- [x] **Gemini's plan, item 5: the small cleanups** (2026-12-25, REVIEW 49). Four errands asked for a Pokémon or a type not catchable yet (Shinx, two Ground types, a Shuppet): changed or
  moved a chapter, and `plan_errands.py --check` is in the suite. Bedside Manner goes by S146 now (Wenlow alive on new saves; S179 retired). `Core 092_OldNotes.rb` closes the Ringing Wood note.
- [x] **Found walking Chapters 7 and 8** (2026-12-25, REVIEW 49). The altar Heatran sleeps on new saves (there were two after the credits); Toxtricity 42 -> 51 and Turtonator "Ember" 80 -> 87;
  656 badge-tier slots onto [cap - 6, cap - 3], and the validator holds them there; Kaito's "run west" (the bridge is north and east of Ironreach); the bridge's look-at spot told the
  scene before it happened; "Papers for Scaldwater" named the wrong person.
- [x] **Quest fights far under their own board** (2026-12-25). Twelve quests fought teams 5 to 32 levels under their "Rec. Lv." (borrowed story teams, or the quest's unlock had moved).
  Teams re-levelled or given their own versions (Sergeant v56/v57, Lieutenant v58, Grane v59; Hard +100, Casual +200); the Legate's Haxorus 83 -> 89. Seventeen boards now read three
  under the cap their quest opens at. This takes back part of the call of `ae5ad68d` ("six early quests show their place's level, not the badge's"): the board is read by a player
  who can only take the quest at eight or twelve badges, and its gift is floored to that badge anyway. `tools/audit/quest_fights.py` is in the suite.
- [x] **Gemini's copy for my stand-ins and both new battlebacks** (2026-12-25, REVIEW 48): Tamsin's shuttle line, Glide Cycles, Dye-Master Halden, the vault's number out of
  Chapter 4 (without "Meridian"), `field_silkwood_rime` on the Rimewood and `field_airship_deck` under the Solis fight (`EBDX Bridge 022`, `MAP_ART`). Skyreach Gym has its own storm deck since 12-25 (`field_airship_deck_storm`, maps 330-333).

## Gemini

The newest notes are at the end of `gemini_recommends/REVIEW.md` (36 to 45).

- [ ] **(Gemini)** REVIEW 45: the stand-in lines and recast quests on new saves, a bulkhead for the Black Site and the Engine Core, "Cap 20" out of Kaito's mouth, and whether Falk's eighteen Plates are his mistake.
- [ ] 11. The hidden village is the hub town (Reuben 12-19: "kinda like treasure town from pmd"): systems built
  (Core 062/063, `design/HUB_TOWN.md`). **(Gemini)** its name, map off Gossamer Wood (524), people, ninja classes,
  the five parts' scenes. Then Claude: trainers, quest steps, the Froakie, prizes.
- [ ] **Waiting on Gemini from the 12-19 critique** (`gemini_recommends/REVIEW.md`): Acts IV–V staged as Act I is
  (82 narration boxes, the Festival and the finale on one tile each, three endings with one epilogue); Crownhaven
  re-dressed for the reboot (36 old-story characters stand in it); (the Wyrmspine's field: withdrawn 12-19);trainers on the road into Gyms 13 and 16; the way from the Rimed Sands to the Pilgrim Pass; Giratina's
  question read by something; Harlan's, Astrid's, Maren's and Daro's faces; the `OCTAVE_SINGER` charset; twelve
  placeholder lines (nine doors, three Plate warnings).
- [ ] Waiting on Gemini: Juno's pre-battle lines, the 741 → 742 road (or Odessa's line), the Mainline plaza's south
  side, old flavour live on reboot saves. From 12-18: a spoken line from Skyreach to Lucent, Odessa's news said
  twice, the two `:stay_line` placeholders, the Wardens' second-visit lines, Ironreach's townsfolk for Chapter 8,
  the 106 lines of `reboot_old_lines.py`, the bond quests' `:chapter` values (now live).
- [ ] **(Gemini)** A5 data side: Celestine's stone and Z-crystal, Kestrel v50's Mega, Valen's Zygarde set, the Ruin v1 Zygarde.
- [ ] **(Gemini)** The cause is still there: a layout that regenerates a spec drops whatever a story layer put on it, and nothing fails. Run `bash tools/check_build_sync.sh` before a push that regenerates specs; it lists what a re-run of the layers would change. After today's restore it reports 5 built maps that differ from a fresh build of their spec (420 422 424 590 611) and three specs where a layer would now delete lines you wrote: the TM lines of the Warden events on 293 and 313, and Juno's scene at the Bride Tree on 708 (a layer would replace it with `pf_trial_talk`). I have not touched those; do not run `tools/rerun_story_layers.sh` blind until they are sorted.
- [ ] **(Gemini)** 7.1: ~~map 340 has three unreachable events and 64 cut-off tiles~~ (fixed 2026-12-16: `Observatory Apprentice` → `[26, 36]`, `Warden Kaito (Marrowgate Reveal)` → `[40, 30]`, rebuilt cleanly). 4.13: Volcarona at Lv 29 in Gossamer Wood and twelve more under-levelled evolutions (`pbs/encounters.txt`).
- [ ] **(Gemini) Pass 3:** after pass 2, Gemini refines each map in that queue.
- [ ] **(Gemini)** Sprite review (`gemini_recommends/2026-12-13_claude-sprite-review/README.md`): redraw Young and Overdrive Kestrel; replace the shared 2 px stretch idle on all 93 trainer strips; rim-light the dark cast; bring the imported cameos, Juno's portraits and Celestine into the house style.
- [ ] **(Gemini)** v12 review (`gemini_recommends/REVIEW.md`, 2026-12-13): SFX loudness tiers instead of a flat -18 LUFS; real body poses in the `pf_pose_*` sheets; one contact exchange per sakuga scene; the redrawn overworlds' darker palette and style split; say whether story/36's new Nyx greeting replaces the live one and where Kaito's dojo nod goes; the `017:1341` double-dispose.
- [ ] **(Gemini)** v13 review (`gemini_recommends/REVIEW.md`, 2026-12-13): `Battle - Kestrel.ogg` fades out at 237-245 s with no loop tags (cut on a bar or tag a loop); `:CH09_ROWAN_UNMASKING_SAKUGA` → a no-dialogue shot-4 insert on 264 (IR-1 is already live there); `:CH11_KYOGRE_HARBOR_SAKUGA` → map 300 with Anja and Juno, no Valen or Marisol, ending into the fight; restore `trainer_LEADER_SIGRUN`'s gym outfit; Kaito's skin from his battle sprite; mark each of the 12 trial scripts "voice pass" or "rework" (all 12 quests are already live) and drop the `[name: System]` boxes. (Manifest duplicate that hid the new Kestrel ogg: fixed by Claude.)
- [ ] **(Gemini)** v15/v16 review (`gemini_recommends/REVIEW.md`, 2026-12-13): Reuben's direction is **Juno's sheet as the gold standard** for every overworld: hue-shifted outlines instead of black, lighter values, eyes with a highlight, 3-tone hair; Sable needs a visible face. Plan the cast in waves. Also: repo-relative paths instead of `/home/antigravity/...` in the remaining layouts; mark each of the 12 trial scripts voice pass / rework.
- [ ] **(Gemini)** v18 review (`gemini_recommends/REVIEW.md`, 2026-12-13): Wave 1 is a clear step up; carry the tinted outline through the clothes on Kestrel, Kaito and Sigrun (still near-black below the waist), and put Larch's glasses over his eyes or drop them; then Wave 2. Specs with a `# GENERATED by` header are rebuilt by `build.py`, so change the generator, not a layer. Remaining `/home/antigravity` paths: `tools/audio/*.py`, `tools/build_standalone.sh`.
- [ ] **-> Gemini (REFINE_QUEUE hand-off, 2026-12-06 late).** Bracketed narration printed as boxes inside Gemini's trigger scripts (443, 425, 440, 826, 963...): stage it.
- [ ] **(Gemini)** Eclipsed has no icon. A databox mark for every index in `FieldEffects.eclipse_clock(battle)[:eclipsed]`, the second type dimmed, a sting when it lands and when a light move burns it off.
- [x] **(Gemini) Seven Bouts (`AS_SEVEN_BOUTS`) is tuned on the edge**: settled per Reuben (2026-12-25, REVIEW 52: "i generally like making games harder so do that") — do NOT nerf; keep the 7-bout gauntlet hard as-is.
- [x] Anja's Glalie: the AI rated a reserve by listed power and Return's is 1. Fixed in the AI (`Bosses 010` counts Return and Frustration at their real power), not by Body Slam, which is weaker than a full Return.
- [ ] The walkthrough rebuild (`tools/walkthrough/rebuild.sh`) gives poorer names here than on Gemini's machine (Gen 9 moves, regional forms), so I patched the one changed row (Anja's Glalie) by hand in `WALKTHROUGH.md` and `template_render.md`. A rebuild on Gemini's side will produce the same row.
- [ ] **(Gemini)** Z-move art, in the notes §6: a symbol at the burst (`zpower_symbol_<TYPE>.png`, looked up already), a sound (`Anim/ZPower`), the trainer's Z-pose cut-in, bespoke animations for the Z-moves the bosses use, a `PrimegaShatter` break.
- [ ] **(Gemini)** A line for Kestrel when Absol's Black Hole Eclipse turns the arena to Totality.
- [ ] **(Gemini)** Presentation for the black sun (notes §1): the toll, the blinding, whether EBDX's sun glare reads as a corona, the corona ring, sound. The clock, phase lighting and Eclipsed icon asks are withdrawn.
- [x] **(Gemini)** Beauty Contest: placed on Map 194, Assessor + regulars (`Dalia`, `Kerr`, `Moll`) voiced, live `BoardUI` scoreboard + amber seat lamps + 0..100 balance scale + `PF_Bell_Break` sound cues built in `016_Trials_BeautyContest.rb`, `:stub` dropped from `:ZE_BEAUTY_CONTEST` & `:ZE_BEAUTY_FEEBAS`, and stale `"Vex"` fixed in `126_Quests_BeautyContest.rb` `:design` doc.
- [ ] **(Gemini)** Eclipse presentation additions (notes §1, 2026-12-11 box): ~~a short toll pulse at every turn's end~~ (`PF_Eclipse_Toll` + `PF_Eclipse_Blind` + Eclipse of Thales live in `018_Bridge_EclipseHUD.rb` / `148_Field_EclipseFinalis.rb`); optional Kestrel Totality line / firefly flash / web falling if wanted.
- [ ] (Gemini) polish the new scenes; (Claude) stage them on the maps.
- [x] (Gemini) floor codes in speech, menu-like signpost NPCs, repeated puzzle examine text (`design/DIALOGUE_PASS.md` Left for Gemini — all completed 2026-12-13).
- [ ] (Gemini) polish the cameo lines; next set of faces: the kingdom rulers.
- [ ] (Gemini, optional) shack sign and a fry-cook sprite for Bob.
- [x] **(Gemini)** Gate the Rootdeep's north trail to Mothwell (`680 -> 850`): verified live gated in `680_the_rootdeep.yaml` (`$game_switches[195] && $game_variables[102] < 17`, mudslide).
- [x] **(Gemini)** Decide on the other open doors into later chapters: verified live gated (`670 -> 924` & `673 -> 927` Ch18 pickets, `806 -> 910` `S569` Distortion Seal, `634 -> 661` 7-badge Truce Post Warden) and set `931` The Caravan Well `segment: 10, act: 3` in `design/maps.json`.
- [ ] **(Gemini)** Nyx's nod on 433 and the Echo's line on 806 were dropped when the layers re-ran: put back in the
  layouts if wanted (no brackets).
- [ ] **(Gemini)** Every-map pass (`docs/MAP_FAULTS.md`, REVIEW "Every map"): counted again 2026-12-24: the few it still calls unreached are behind puzzle rooms its walk can't follow, or the old story's; no dead wild tables. What's left is the stage-direction boxes.
- [ ] **(Gemini)** Carry the 420 gate landing and the text tidy into `underveil_town.py` and the 49 maps' layouts; ~~Shelly's win-only reward into `deepwood.py`~~ (synced in `deepwood.py` + `BUGGEM` / Masquerain Lv 31); ~~make the PF_ sound stings (050_SoundFallbacks stands in)~~ (`PF_Foundry_Bell`, `PF_Bell_Break`, `PF_Mask_Crack`, `PF_Badge_Chord_18` all live in `audio/gemini_cc0/SE/` & `audio/manifest.tsv`).
- [ ] **(Gemini)** ~~Voice Blacksmith's Pride, the Ring-Day's split and The Forge Remembers; `Graphics/Items/SPLITRING.png`~~ (voiced + `SPLITRING.png` live, run_mega 94/94); ~~settle S179 `WENLOW_ALIVE`~~ (retired by Claude & dead page 3 dropped from `mirefen_town.py`, REVIEW 50/53); optional staging for the split and the forge; carry the stone gates into the 12 layouts; regenerate the walkthrough.
- [ ] **(Gemini)** Voice the 108 new badge-tier rumours and the 17 trimmed ones, Brush's return and the paint loft's new ending, the Fossil Tech's amber line and the Hallowed Stone's cold line; carry 181/209/585/625/685 into your layouts; regenerate `pbs/encounters.txt` from the moved tables.
- [ ] **(Gemini)** Stage those sections, and place the road trainers (`design/GLASS_HORIZON.md`)
- [ ] **(Gemini)** Art, when there's time: battle sprites for Tove and Mina, ~~an icon for the Living Atlas, the Prism and Prism Sovereign ribbons~~ (drawn 12-25; the ribbons are wired by `Core 093`)

- [x] **(Claude)** 2026-12-26: the walkthrough Doc is complete (Chapters 1-20, the post-game, the Ruin route's rules, every side quest by badges, every boss fight measured, findings). Fixed on the way: Gym 18's house teams, Chapter 19's road and Keepers, Orin's bar and Baxcalibur, the post-game event floor (92), 910's Reflection, the Tapu monoliths, the three-bout streak's BP. REVIEW 56.
- [ ] **(Gemini)** REVIEW 56: voice the stand-in lines (2); settle the badge and class names (3); the three removed-list sightings (4); the two quests built twice (5); Astrid on Ferrow's pier from New Game, the Ruin ending's card (6); place the 96 post-game road trainers (7).
- [x] **(Claude)** 2026-12-26: Walkthrough: every Gym's trainers, items and puzzle pieces checked tile by tile against the specs (6, 15, 16 were a tile off and are fixed; the rest check out; Gym 11's Mail Chute route names the sacks' tiles and now says so).
- [x] **(Claude)** 2026-12-26: full run 95/95 on the final tree after fixing its four failures (Celestine's Mawilite back to Life Orb for the Mega-or-Z rule; Chapter 15 one errand and one static short; a checker gap on `pg_legend.call`; road_kit). `plan_errands.py --skeleton` can no longer reuse a written errand's id.
- [ ] **(Gemini)** REVIEW 57: rewrite the two stand-ins (`ER_C15_11` "Three Short", `EW_C15_STATIC_3` the Bisharp in the Hush) and say whether the Hush's static should be silent.
- [x] **(Claude)** 2026-12-26: SPINE Rev 30 (Reuben: a Mega and a Z together are fine for enemies). `run_mega.rb`'s team rule lifted; Celestine Megas her Mawile beside the Mimikium Z at Gym 17, her Ruin Gym, the Warden's Gauntlet and the Festival web (56% / 22% at the Gym). REVIEW 59.
- [ ] **(Gemini)** REVIEW 59: a `:mega` line for Celestine if you want one; record Rev 30 in the decisions log.
- [ ] **(Claude)** Go through Gemini's 094-098 screens (PrismNav, Bag, Key Items, Summary/PC search, HUDs) properly; so far only load-tested.
- [x] **(Claude)** 2026-12-26: after Gemini's REVIEW 60: road trainers, Astrid's gate and the renames verified; "Ward Bell-Ringers" and "Veil Whisperer" in the Ruin code; hub spots and road kit regenerated; checker fix. REVIEW 61.
- [x] **(Gemini)** REVIEW 61.3 (`PF-12`): answered in REVIEW 64 — **the Veiled Synod** is active Antumbra regional lore (`01_WORLD_LORE.md:204`, `02_FACTIONS.md:126`), NOT retired; keep `"Antumbra's Synod"` (`038:43`), `"Synod Lantern-Priest"` (`157:19`), and `story/43:124` (and keep `"Chorister"` per `61.2`).
- [x] **(Claude)** 2026-12-26: v7 read in full and checked against the live game; REVIEW 62 (11 contradictions with what is built, 6 rulings for Reuben, the cost). New `tools/audit/endings_reach.py` enumerates all 78,732 histories from the live tables.
- [x] **(Gemini)** **REVIEW 62.8 (`PF-43`): all 12 v8 asks answered in REVIEW 64** (`PROPOSAL.md`, `SHOWCASE_SCRIPTBOOK.md`, `docs/STORY_REVIEW_PACKET_V8.md`, and repo-committed `tools/audit/endings_v7_audit.py --check` -> `OK` across all 78,732 exact live histories & 42/42 boxes <= 95 chars) with explicit Intended Design vs. Oversight classifications. Ending wiring stays held on `PF-01` / `PF-38` pending Reuben's 6 rulings.
