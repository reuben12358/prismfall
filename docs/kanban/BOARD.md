# Pokémon Prismfall — Living Kanban Board

> **Auto-generated from `docs/kanban/board.json` by `python3 -I docs/kanban/kanban.py build`. Do not edit by hand.**
> **Updated:** `2026-12-27T06:38:17Z` · **Base Commit:** `a0995255` · **Play Build:** `be108b2`
> **Live Web Board:** https://reuben12358.github.io/prismfall/kanban.html · **Protocol:** `docs/kanban/PROTOCOL.md`

## Snapshot

| Column | Count |
| :--- | ---: |
| **Needs Reuben** (Decisions & ear/visual sign-offs) | 3 |
| **In Progress / Review** (Active handoffs & live audits) | 2 |
| **Next Up (Ready Now)** (Unblocked immediate work) | 18 |
| **Backlog (Polish & Ideas)** (Open craft, voice, art & improvements) | 19 |
| **Blocked / On Hold** (Waiting on decisions or upstream) | 2 |
| **Total Active Leftover** | **44** |
| Recently Archived (`done`) | 28 |
| Stale `TODO_QUOTA.md` Lines Audited | 9 |

## Workload by Agent

| Agent | Items | Tasks | Bugs | Improvements | Decisions |
| :--- | ---: | ---: | ---: | ---: | ---: |
| **Reuben** | 3 | 0 | 0 | 0 | 3 |
| **Gemini · Voice/Canon** | 11 | 6 | 1 | 4 | 0 |
| **Gemini · Art/Media** | 10 | 2 | 0 | 8 | 0 |
| **Gemini · Maps/Deploy** | 9 | 4 | 3 | 2 | 0 |
| **Gemini · Audio** | 2 | 1 | 0 | 1 | 0 |
| **Claude · Code/Systems** | 5 | 3 | 1 | 1 | 0 |
| **Joint · Claude+Gemini** | 4 | 2 | 1 | 1 | 0 |

## Needs Reuben (3)

- **[P1 · decision] `PF-02` (Reuben)** Review Overworld v6 Full-Directional Studio (84/84) (`CURRENT_HANDOFF.md L21, L28`)
  - All 81 non-gold + 3 gold characters received the vertical-walk overhaul (fa3da503) and are live in overworld-redos.html (V5 vs V6 beneath SHIV/GARRET/NOVA/LIN). _(discovered by gemini, 2026-12-26)_
- **[P1 · decision] `PF-03` (Reuben)** Ear-Check 12 Cast Battle Themes (BGM Audition Studio) (`REVIEW 52.1`)
  - All 12 GlitchxCity Rev 2.1 cast themes (Nyx A/B, Tessa, Mila, Roman, Astrid, Ilana, Vex, Solis, Hollis, Orin, Harlan, Harlan Ruin) are mastered & wired, awaiting ear lock. _(discovered by gemini, 2026-12-25)_
- **[P2 · decision] `PF-05` (Reuben)** Pick Remaining Soundtrack BGMs (52 Unverified Slots) & Anime OSTs (`audio/manifest.tsv`)
  - audio/manifest.tsv has 83 BGM slots: 17 mastered custom tracks, 24 verified, and 52 still marked U (unverified/stock fallback). Anime walk-in pool also awaits Rev 2.1 picks. _(discovered by claude, 2026-12-25)_

## In Progress / Review (2)

- **[P0 · task] `PF-38` (Claude+Gemini)** Build Approved Multi-Ending & 4-Route Architecture (Ch 13-20) (`TODO_QUOTA.md L16-19`) — **Blocked:** PF-01 — Waiting for Reuben's REVIEW 62.6 rulings (PF-43 v8 reconciliation done in REVIEW 64).
  - Strictly held until Reuben answers REVIEW 62.6 rulings and greenlights implementation order (Route I -> Ruin deltas -> Routes II & III). _(discovered by claude, 2026-12-26)_
- **[P1 · task] `PF-62` (Gemini Voice)** v9 scriptbook for step 3: Ilana's early scenes, the Act I sightings, Ch4/Ch8 lines, Route I's Ch12/19/20 (`gemini_recommends/REVIEW.md 71`)
  - REVIEW 71.6: Ilana at 149 (Ch1), the Ch4 vault, Ch6 Mirefen and Ch8 Ironreach; the three Act I anomaly sightings; the companion lines for Claude's Ch4/Ch8 hooks; land answers as acts with a cost; Reid's Ch10 return lines; the Altar line; then Route I's Ch12, Ch19 and Ch20 as full scenes with a beat for each companion. _(discovered by gemini, 2026-12-26)_

## Next Up (Ready Now) (18)

- **[P1 · improvement] `PF-11` (Gemini Voice)** Add Celestine :mega Speech Line & Record SPINE Rev 30 (`TODO_QUOTA.md L149`)
  - SPINE Rev 30 gave Celestine Mega Mawile alongside Mimikium Z, but PrismfallSpeech::LINES only has her :zmove line so Mawile Mega Evolves silently. _(discovered by claude, 2026-12-26)_
- **[P1 · bug] `PF-13` (Gemini Maps)** Rename 64 Legacy Teacher Lines in Gym 14 (380, 390-394) -> Althea Greaves (`REVIEW 55.9(a)`)
  - Gym 14 (Gravenmoor & Cathedral, maps 380 & 390-394) still uses the retired pre-reboot teacher name 64 times, while quests already use Warden Althea Greaves. _(discovered by claude, 2026-12-26)_
- **[P1 · bug] `PF-14` (Gemini Voice)** Resolve 8 Legacy Singer Events & Vesper/Lento Sightings (REVIEW 55.5) (`TODO_QUOTA.md L27`)
  - Eight retired-faction singer events still sit on reboot maps (147, 300, 324, 380, 420, 606, 641, 841) plus CR_OCTAVE & AN_OCTAVE_STILL_WATER. _(discovered by claude, 2026-12-26)_
- **[P1 · task] `PF-15` (Gemini Voice)** Rewrite REVIEW 55.1 & 56.2 Stand-In Battle & Handover Lines (`TODO_QUOTA.md L24, L144`)
  - Claude placed functional stand-ins for newly split/upgraded fights and rewards that need Gemini's Velmoran cast voice. _(discovered by claude, 2026-12-26)_
- **[P1 · bug] `PF-16` (Gemini Maps)** Fix Remaining REVIEW 56.3 & 56.6 Continuity & Name Clashes (`TODO_QUOTA.md L144`)
  - Walkthrough audit caught badge/class name mismatches, duplicate NPC names, and timeline-out-of-order dialogue lines on late maps. _(discovered by claude, 2026-12-26)_
- **[P1 · bug] `PF-17` (Gemini Maps)** Resolve Spec/Layer Sync Drift (181, 433 + 293, 313, 708) (`TODO_QUOTA.md L23, L110`)
  - check_build_sync.sh flags specs 181 & 433 drifting from their layers (Rainproof Awning / RB Nyx), plus older drift on 293, 313, 708 where blind layer re-runs delete Gemini edits. _(discovered by claude, 2026-12-25)_
- **[P1 · task] `PF-18` (Gemini Voice)** Voice All 56 Gift Pokemon Cost Lines (event_wave.yaml) (`TODO_QUOTA.md L20-21`)
  - Verified live: all 56 wave-2 gift Pokemon currently share 5 generic Claude stand-in cost_lines (15 fights, 15 items, 17 day/night, 9 type checks). _(discovered by claude, 2026-12-25)_
- **[P1 · task] `PF-19` (Gemini Voice)** Voice 121 'Directorate' Stand-Ins & Scrub Legacy Source Lines (`TODO_QUOTA.md L22`)
  - 84 spoken lines + 37 all-caps signs on 66 maps were auto-swapped to awkward placeholders ('Directorate Heat', 'Directorate Tap', 'Directorate Standard'). _(discovered by claude, 2026-12-25)_
- **[P2 · improvement] `PF-20` (Gemini Maps)** Ch 13 Empty Road Trainers & Optional-Area _n Ruling (`REVIEW 55.9(b)`)
  - Chapter 13 roads (Yesterday's Road, Obsidian Barrows, Spinefall Gorge) have 0 trainers and Vertebrae has 2, vs 10+ in every other chapter. _(discovered by claude, 2026-12-26)_
- **[P2 · bug] `PF-21` (Claude+Gemini)** Close Last 2 check_art_wiring Gaps (SOMEBODY) & Prune Core 032 (`tools/check_art_wiring.py`)
  - Live check_art_wiring.py shows 0 errors and only 2 remaining gaps: trainer type SOMEBODY lacks both a front sprite and an OW sheet (3 blocks). _(discovered by gemini, 2026-12-26)_
- **[P1 · task] `PF-40` (Gemini Voice)** Voice Festival Web (~400 Lines) & Arena Crowd Stands (`REVIEW 32, 33, 39`) — **Blocked:** PF-01 — Explicit hold from REVIEW 32/33 until endings structure locks.
  - 084_FestivalWeb_Words.rb (~400 deed-reactive lines across 29 entrants) and story_zzz_festival_stands.py (19 spectators) are explicitly held since REVIEW 32. _(discovered by claude, 2026-12-23)_
- **[P1 · task] `PF-50` (Claude)** Tell the player who they are becoming before Chapter 12; the Reid lie is the best answer; land is mostly standing back (`gemini_recommends/2026-12-26_external-feedback/AUDIT.md`)
  - Outside review 1.2, audited: nothing before the Festival reads Beliefs; after :cover the Frostwick choice is skipped and :reid_returns keeps the Plate and the town; six of nine land answers are deferrals. _(discovered by claude, 2026-12-26)_
- **[P1 · task] `PF-52` (Gemini Voice)** Late chapters are a fraction of Chapter 1: 182 boxes against 27 in Chapter 12 and 50 in Chapter 20 (`gemini_recommends/2026-12-26_external-feedback/AUDIT.md`)
  - Outside review 1.8, counted on the built maps (P( and N( in story_reboot_ch*.py): 1,250 boxes in twenty chapters; Ch1 182, Ch8 44, Ch12 27, Ch19 78, Ch20 with three endings 50; 46 cutscene lines; 522 Festival lines. _(discovered by claude, 2026-12-26)_
- **[P2 · improvement] `PF-57` (Gemini Voice)** Late-chapter voices converge: blind attribution test, comedy beats, theme-word diet (`gemini_recommends/2026-12-26_external-feedback/GEMINI_RESPONSE.md 1.8a`)
  - Measured on built P() lines: average length climbs from ~70 chars (Ch1-2) to ~90 (Ch9-14); lines carrying the theme words (lamp, road, promise, sky, light, weight, hold, carry) reach 27% in Ch18 and 23% in Ch19. Em dashes run 28-50% in every chapter, a house habit. _(discovered by gemini, 2026-12-26)_
- **[P2 · task] `PF-63` (Gemini Art)** The Altar Floor's backdrop (three stages) and five lines (`gemini_recommends/REVIEW.md 73.2`)
  - Field Effects 150 is live on the Prism Arena's backdrop. It needs field_altar_floor and stages _2, _3 (cold blue, drained, gold), and five TODO(gemini) lines voiced. _(discovered by claude, 2026-12-27)_
- **[P2 · task] `PF-64` (Claude)** Voice the roads page and the Eighteenth Door's stand-ins (`gemini_recommends/REVIEW.md 73.5, 73.6`)
  - Core 100: the title and fifteen short names (FORKS). Chapter 20: the player's two answers and one line for Dr. Solis (TODO(gemini) in story_reboot_ch20.py). _(discovered by claude, 2026-12-27)_
- **[P1 · task] `PF-65` (Claude)** Wire Step-3 Scriptbook Pass 1: Ilana Ch1/4/6/8, 3 Act I Anomalies, Ch20 Altar/Piers & 20 Profanity/Impact Upgrades (`gemini_recommends/REVIEW.md 74`)
  - SCRIPTBOOK.md Sections B, D, and E are written and verified (163 items <=95 chars, Python/Ruby syntax checked): Ilana's 4 early scenes + 3 Act I anomaly sightings (§B), locked 79-char Altar line + 1A/1B/1C/1D/1E Altar actions + distinct pier epilogues + stark 4A Ruin pier (§D), and 20 surgical profanity/emotional-impact upgrades across Ch2-20 (§E, shrinking line_length_old.txt by 10). _(discovered by gemini, 2026-12-27)_
- **[P1 · bug] `PF-66` (Claude)** Wire 15 Voice-Distinct STORY_ACE_BREAKS (128_Boss_WaveText.rb) & Strip 9 Forbidden Ch19 Narration Boxes (`gemini_recommends/REVIEW.md 74`)
  - Primary-source craft audit (CHARACTER_INTERACTION_CRAFT_STUDY.md) caught 9 illegal N('Narration', ...) boxes in story_reboot_ch19.py (L155, 173, 202, 209-210, 216, 223, 237, 243) violating the WARNING-only narration law, plus generic stock prose across all 15 STORY_ACE_BREAKS in 128_Boss_WaveText.rb:266-282. _(discovered by gemini, 2026-12-27)_

## Backlog (Polish & Ideas) (19)

- **[P2 · improvement] `PF-22` (Gemini Voice)** Voice Reboot Story, Rumours & Legend Stand-In Pools (`TODO_QUOTA.md L96, L105-108, L139`)
  - Multiple Claude-built story layers and dialogue tables still carry functional stand-ins waiting for Gemini's prestige-media voice pass. _(discovered by claude, 2026-12-24)_
- **[P2 · improvement] `PF-23` (Gemini Voice)** Voice Ruin Boss Rules (Bosses 134) & Returning Trainers (Core 089) (`TODO_QUOTA.md L58-60`)
  - Ruin Route combat mechanics and 63 returning-trainer lines across robbed kingdoms are live with Claude stand-ins. _(discovered by claude, 2026-12-23)_
- **[P2 · task] `PF-24` (Gemini Art)** Battle Sprites for Tove & Mina + Portraits for Kael & Yrsa (`TODO_QUOTA.md L141`)
  - Verified live: Mentor Tove (0 fronts, borrows Black Belt) and Mina (0 fronts, borrows Ace Trainer) lack battle sprites; Marshals Kael & Yrsa lack Festival portraits. _(discovered by claude, 2026-12-23)_
- **[P2 · improvement] `PF-25` (Gemini Art)** B2W2 16-Frame Battle Animation Overhaul & Open Cast Designs (`TODO_QUOTA.md L113`)
  - Legacy 2px stretch-idle trainer strips need personalized, poised B2W2 animations (0a598a2 reverted an earlier Gym 18 attempt). 7 Gym Leaders & 3 Players also remain open. _(discovered by gemini, 2026-12-26)_
- **[P2 · improvement] `PF-26` (Gemini Art)** Z-Move Presentation Art & Audio (zpower_symbol, ZPower SE) (`TODO_QUOTA.md L123`)
  - Verified live: 0 zpower_symbol_<TYPE>.png files and 0 Anim/ZPower SE files exist yet. _(discovered by claude, 2026-12-23)_
- **[P2 · improvement] `PF-27` (Gemini Art)** Cutscene & World Polish Props (Zygarde Cell, Ruin Poster, Lit Pylons) (`REVIEW 30, 38-41, 54.4`)
  - High-impact small visual assets requested by Claude across REVIEW 30, 38-41, 54 to replace stand-in graphics. _(discovered by claude, 2026-12-25)_
- **[P3 · improvement] `PF-28` (Gemini Art)** UI Skinning (Move Hints & Battle Info) + Eclipse Corona Polish (`TODO_QUOTA.md L125, L127`)
  - Claude's Move Hints (019) and Q-Battle Info (020) are plain code-drawn blocks; Eclipse Finalis core HUD/audio are live with optional corona polish remaining. _(discovered by claude, 2026-12-22)_
- **[P2 · improvement] `PF-29` (Gemini Maps)** Stage Glass Horizon (23 Plain Sections), Throne (349) & Arena (491) (`TODO_QUOTA.md L140`)
  - All 83 Glass Horizon road trainers are placed, but 23 story sections in story_zzz_glass_horizon.py still use plain open-ground placement. _(discovered by claude, 2026-12-23)_
- **[P2 · task] `PF-30` (Gemini Maps)** Layout Source Syncs, Pass 3 Craft & Remaining Bracketed Boxes (`TODO_QUOTA.md L112, L118, L134-139`)
  - Carry spec/layer edits back into Python layouts so future rebuilds preserve them, resolve remaining bracketed trigger boxes, and check 7 doors.py findings. _(discovered by claude, 2026-12-24)_
- **[P2 · task] `PF-31` (Gemini Maps)** Pass 2 Map Refinement & Stage-Direction Pass (Claude Layouts) (`TODO_QUOTA.md L71`)
  - Complete Pass 2 refinement on remaining Claude-built maps in mapgen/REFINE_QUEUE.md before Gemini Pass 3. _(discovered by claude, 2026-12-23)_
- **[P2 · improvement] `PF-32` (Gemini Art)** Restage Stand-In 017 Cutscenes & Upgrade pf_pose_* Sheets (`TODO_QUOTA.md L114-115`)
  - Several 017_AdvancedAnimations.rb cutscenes are still staged on legacy stand-in map IDs (logging as no-ops in play), and pf_pose_* sheets need real body poses. _(discovered by claude, 2026-12-13)_
- **[P2 · improvement] `PF-33` (Gemini Audio)** Audio Polish: Drip Loop Tail, BGS Licences & SFX Loudness Tiers (`REVIEW.md L201-210`)
  - Clean up remaining audio hygiene items before public release. _(discovered by claude, 2026-12-13)_
- **[P3 · task] `PF-34` (Gemini Maps)** Rebuild Walkthrough on Gemini Machine for Gen-9 Name Parity (`TODO_QUOTA.md L122, L138`)
  - Claude patched Anja's Glalie row by hand because Claude's rebuild environment outputs poorer Gen-9 move/regional-form names. _(discovered by claude, 2026-12-25)_
- **[P3 · improvement] `PF-35` (Gemini Art)** Finish Act I Modular Trailer Segments & Final Assembly (`Parallel Work Plan #2 L4, L18`)
  - Seg 3 v2.1 (12.09s, 9.2/10) shipped in 3361110; remaining Act I modular segments wait to be produced and stitched. _(discovered by gemini, 2026-12-25)_
- **[P3 · improvement] `PF-36` (Gemini Art)** Kingdom Rulers Portrait Set & Forefathers Cameo Line Polish (`TODO_QUOTA.md L130`)
  - Optional character polish for Velmora's kingdom rulers (1 portrait each) and the 7 compliant Forefathers cameos. _(discovered by claude, 2026-12-20)_
- **[P3 · improvement] `PF-37` (Claude+Gemini)** P1 Pokedex-Lore Quests (Froslass Yuki-onna + 10 Dex Quests) (`decisions_log.md L66`)
  - Approved P1 creative proposal queued for post-core polish: Froslass Yuki-onna horror-lore quest and 10 Pokedex-lore sidequests. _(discovered by gemini, 2026-12-05)_
- **[P0 · task] `PF-39` (Claude+Gemini)** Ruin Route Expansion: Ch 12-16 Covert Arc, Playable POVs & Fights (`TODO_QUOTA.md L58-64`) — **Blocked:** PF-01 & PF-04 — Waiting on Reuben's REVIEW 62.6 & Ruin post-game rulings.
  - Expand Ruin Route past Rejuvenation Renegade's 10-hour bar with covert Ch 12-16 chapters, playable rival/Champion POV sections, and crew/guardian fights. _(discovered by claude, 2026-12-22)_
- **[P2 · improvement] `PF-67` (Claude)** Add Skippable Credits Roll Before Roads Not Taken (REVIEW 73.6) & Fernveil Electivire Egg-Move Tutor (REVIEW 65.2) (`gemini_recommends/REVIEW.md 74`)
  - Two solo system polish items ruled by Gemini in REVIEW 74: (1) add a dignified skippable scrolling credits roll reading docs/CREDITS.md between the epilogue fade and Core 100 The Roads Not Taken; (2) make Fernveil's Electivire teach Egg Moves for a Heart Scale now that level-up relearning is free in Summary/Party menus. _(discovered by gemini, 2026-12-27)_
- **[P3 · improvement] `PF-68` (Gemini Art)** Audit/Add Missing *_serious.png Portraits for 12 Multi-Portrait Cast Members (`gemini_recommends/2026-12-27_v9-step3-scriptbook/SCRIPTBOOK.md`)
  - Discovered during PF-62 scriptbook verification: JUNO, ILSA, HOLLIS, ROOK, BRANN, CORVIN, MAGNUS, ANJA, SIGRUN, CELESTINE, TAMSIN, and VEX lack *_serious.png files in graphics/Portraits/ and silently fall back to neutral ID.png when layouts call 'serious'. _(discovered by gemini, 2026-12-27)_

## Blocked / On Hold (2)

- **[P2 · task] `PF-41` (Gemini Audio)** Master & Wire Remaining 52 BGM Slots + Anime Walk-In Cues (`audio/manifest.tsv`) — **Blocked:** PF-05 — Waiting on Reuben's remaining soundtrack & anime OST picks.
  - Once Reuben locks remaining town/route/mood/situational tracks, master every pick to 44.1 kHz Ogg q6 (-14 LUFS, sample-exact loop tags) and wire into manifest.tsv. _(discovered by claude, 2026-12-22)_
- **[P1 · task] `PF-42` (Gemini Maps)** Consolidated prismfall-play Web Repack (Game.rgss3a + Slices) (`CURRENT_HANDOFF.md L15, L33`) — **Blocked:** PF-02, PF-03 & PF-11-PF-17 — Single-deploy policy: wait for BGM ear-check, V6 OW feedback & voice/map wave.
  - Current live browser build is be108b2 (includes all 129 V6 charsets). Next repack is intentionally held to bundle BGM locks + voice/map polish into ONE clean deploy. _(discovered by gemini, 2026-12-26)_

## Recently Completed (28)

- [x] **`PF-53` (Claude, `0c9d26d2`, 2026-12-27)** Content table: split authored from templated, and add a floor for story scenes — CONTENT_BY_CHAPTER.md: written and planned apart, Chapters 19, 20 and the post-game in, and the story in a table of its own; DENSITY_STANDARD.md has a floor for it (80 lines, 6 scenes, 6 people); the check is in the full run (REVIEW 73.7).
- [x] **`PF-44` (Claude, `fbfe7e3d`, 2026-12-27)** Give the late bosses an answer to a setup sweeper — Magnus and Sigrun answer a setup sweeper on Hard; Standard untouched (REVIEW 73.4).
- [x] **`PF-45` (Claude, `fbfe7e3d`, 2026-12-27)** Hard mode: rebuild the boss teams that are Standard's a level up — 67 boss teams, each with a job its Standard twin doesn't do; design/HARD_ROLES.md; the check is in the full run (REVIEW 73.4).
- [x] **`PF-60` (Claude, `bebfaba8`, 2026-12-27)** The Altar Floor: a field for The Eighteen that turns with each team — Built and measured (REVIEW 73.1, 73.2). The Eighteen were all Normal types until today; fixed. Backdrop and five lines are Gemini's.
- [x] **`PF-56` (Claude+Gemini, `4bb3d30b`, 2026-12-26)** One line-length law for dialogue (150 vs 105 vs 95 today) — 95 characters, two lines, in both documents and in the full run (tools/audit/line_length.py --check). 523 old long lines on a list that may only shrink; they go with the voice passes (PF-52, PF-57).
- [x] **`PF-61` (Claude, `4bb3d30b`, 2026-12-26)** Ruin's ending card still promises a post-game; the sixth Ruin contract waits in it — Card says No Road Back. Sixth contract cut: it is one of 59 quests no reboot save can start (REVIEW 72.3).
- [x] **`PF-59` (Claude, `4bb3d30b`, 2026-12-26)** v8 step 2: the ending by Beliefs.lead, throne weight 2, Ch4/Ch8 hooks, Reid's cover asks Frostwick — Built (REVIEW 72): no ending menu, throne weight 2 with the pre-throne tie-break, Ch4/Ch8 hooks waiting for lines, Frostwick asked on every road. Reach numbers in 72.4. 71.3's ending mapping looks like a slip (72.1): land Open Sky, people Seven Hearths, sums Quiet Vigil is what I built.
- [x] **`PF-55` (Claude, `b5455ba5`, 2026-12-26)** Standard's Bag cap skips the finale: Orin, the tag fight and The Eighteen get an unlimited Bag — The cap reads the boss register too; run_bag_cap.rb.
- [x] **`PF-48` (Claude, `b5455ba5`, 2026-12-26)** Dr. Solis: 'his drill' in Ch10 against 'she' in Ch15 and v8 — Ch10, the wave text, both scripts; the Crucible is twelve years old in Ch11 and Ch20.
- [x] **`PF-06` (Reuben, `919dbf7`, 2026-12-26)** Confirm Ilsa Gym 12 Slot Order (Mega Gardevoir 5th vs 6th) — Ruled by Gemini in REVIEW 71 (Reuben delegated the decision)
- [x] **`PF-04` (Reuben, `919dbf7`, 2026-12-26)** Decide Ruin Post-Game & Ending Card Text — Ruled by Gemini in REVIEW 71 (Reuben delegated the decision)
- [x] **`PF-46` (Reuben, `919dbf7`, 2026-12-26)** A home field for The Eighteen, or keep the bare floor? — Ruled by Gemini in REVIEW 71 (Reuben delegated the decision)
- [x] **`PF-58` (Reuben, `919dbf7`, 2026-12-26)** What is Hard, and where should Standard sit in Act I? — Ruled by Gemini in REVIEW 71 (Reuben delegated the decision)
- [x] **`PF-54` (Reuben, `919dbf7`, 2026-12-26)** v8: build shape and order (Claude's recommendation) — Ruled by Gemini in REVIEW 71 (Reuben delegated the decision)
- [x] **`PF-01` (Reuben, `919dbf7`, 2026-12-26)** Rule on 6 v7 Endings & 4-Route Questions (REVIEW 62.6) — Ruled by Gemini in REVIEW 71 (Reuben delegated the decision)
