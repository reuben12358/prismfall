# Pokémon Prismfall — Living Kanban Board

> **Auto-generated from `docs/kanban/board.json` by `python3 -I docs/kanban/kanban.py build`. Do not edit by hand.**
> **Updated:** `2027-01-02T09:33:58Z` · **Base Commit:** `281d61cb` · **Play Build:** `be108b2`
> **Live Web Board:** https://reuben12358.github.io/prismfall/kanban.html · **Protocol:** `docs/kanban/PROTOCOL.md`

## Snapshot

| Column | Count |
| :--- | ---: |
| **Needs Reuben** (Decisions & ear/visual sign-offs) | 3 |
| **In Progress / Review** (Active handoffs & live audits) | 4 |
| **Next Up (Ready Now)** (Unblocked immediate work) | 8 |
| **Backlog (Polish & Ideas)** (Open craft, voice, art & improvements) | 26 |
| **Blocked / On Hold** (Waiting on decisions or upstream) | 2 |
| **Total Active Leftover** | **43** |
| Recently Archived (`done`) | 49 |
| Stale `TODO_QUOTA.md` Lines Audited | 9 |

## Workload by Agent

| Agent | Items | Tasks | Bugs | Improvements | Decisions |
| :--- | ---: | ---: | ---: | ---: | ---: |
| **Reuben** | 3 | 0 | 0 | 0 | 3 |
| **Gemini · Voice/Canon** | 4 | 1 | 0 | 3 | 0 |
| **Gemini · Art/Media** | 11 | 2 | 1 | 8 | 0 |
| **Gemini · Maps/Deploy** | 4 | 3 | 0 | 1 | 0 |
| **Gemini · Audio** | 1 | 1 | 0 | 0 | 0 |
| **Claude · Code/Systems** | 17 | 6 | 8 | 3 | 0 |
| **Joint · Claude+Gemini** | 3 | 2 | 0 | 1 | 0 |

## Needs Reuben (3)

- **[P1 · decision] `PF-02` (Reuben)** Review Overworld v6 Full-Directional Studio (84/84) (`CURRENT_HANDOFF.md L21, L28`)
  - All 81 non-gold + 3 gold characters received the vertical-walk overhaul (fa3da503) and are live in overworld-redos.html (V5 vs V6 beneath SHIV/GARRET/NOVA/LIN). _(discovered by gemini, 2026-12-26)_
- **[P1 · decision] `PF-03` (Reuben)** Ear-Check 12 Cast Battle Themes (BGM Audition Studio) (`REVIEW 52.1`)
  - All 12 GlitchxCity Rev 2.1 cast themes (Nyx A/B, Tessa, Mila, Roman, Astrid, Ilana, Vex, Solis, Hollis, Orin, Harlan, Harlan Ruin) are mastered & wired, awaiting ear lock. _(discovered by gemini, 2026-12-25)_
- **[P2 · decision] `PF-05` (Reuben)** Pick Remaining Soundtrack BGMs (52 Unverified Slots) & Anime OSTs (`audio/manifest.tsv`)
  - audio/manifest.tsv has 83 BGM slots: 17 mastered custom tracks, 24 verified, and 52 still marked U (unverified/stock fallback). Anime walk-in pool also awaits Rev 2.1 picks. _(discovered by claude, 2026-12-25)_

## In Progress / Review (4)

- **[P2 · improvement] `PF-22` (Gemini Voice)** Voice Reboot Story, Rumours & Legend Stand-In Pools (`TODO_QUOTA.md L96, L105-108, L139`)
  - Multiple Claude-built story layers and dialogue tables still carry functional stand-ins waiting for Gemini's prestige-media voice pass. _(discovered by claude, 2026-12-24)_
- **[P0 · task] `PF-38` (Claude+Gemini)** Build Approved Multi-Ending & 4-Route Architecture (Ch 13-20) (`TODO_QUOTA.md L16-19`) — **Blocked:** PF-01 — Waiting for Reuben's REVIEW 62.6 rulings (PF-43 v8 reconciliation done in REVIEW 64).
  - Strictly held until Reuben answers REVIEW 62.6 rulings and greenlights implementation order (Route I -> Ruin deltas -> Routes II & III). _(discovered by claude, 2026-12-26)_
- **[P1 · task] `PF-76` (Claude)** Hand-drawn maps: the whole game, to the standard of the real ones (`gemini_recommends/REVIEW.md 82 to 90`)
  - 81 maps are drawn by hand and in the game: roads 1 to 18. Reuben 2026-12-28: a step in the right direction, not perfect, strive for perfection. So they were measured against Emerald's routes (design/MAP_STUDY.md) and every one gets redrawn to that standard. 12 done so far: mapgen/natural/standard.txt has the list, tools/audit/map_habits.py holds them to it. Next: the other 69, then road 19 (892, 880, 893), then the towns. _(discovered by claude, 2026-12-27)_
- **[P0 · task] `PF-85` (Claude)** Re-house every town with real buildings (Saltmere done), then replace code-made rock and rooms
  - tools/art/real_kit.py, docs/real_kit. Painted buildings left: /home/claude/scripts/painted.py _(discovered by reuben, 2027-01-02)_

## Next Up (Ready Now) (8)

- **[P2 · bug] `PF-21` (Claude)** Close Last 2 check_art_wiring Gaps (SOMEBODY) & Prune Core 032 (`tools/check_art_wiring.py`)
  - Live check_art_wiring.py shows 0 errors and only 2 remaining gaps: trainer type SOMEBODY lacks both a front sprite and an OW sheet (3 blocks). _(discovered by gemini, 2026-12-26)_
- **[P1 · task] `PF-52` (Gemini Voice)** Late chapters are a fraction of Chapter 1: 182 boxes against 27 in Chapter 12 and 50 in Chapter 20 (`gemini_recommends/2026-12-26_external-feedback/AUDIT.md`)
  - Outside review 1.8, counted on the built maps (P( and N( in story_reboot_ch*.py): 1,250 boxes in twenty chapters; Ch1 182, Ch8 44, Ch12 27, Ch19 78, Ch20 with three endings 50; 46 cutscene lines; 522 Festival lines. _(discovered by claude, 2026-12-26)_
- **[P2 · improvement] `PF-57` (Gemini Voice)** Late-chapter voices converge: blind attribution test, comedy beats, theme-word diet (`gemini_recommends/2026-12-26_external-feedback/GEMINI_RESPONSE.md 1.8a`)
  - Measured on built P() lines: average length climbs from ~70 chars (Ch1-2) to ~90 (Ch9-14); lines carrying the theme words (lamp, road, promise, sky, light, weight, hold, carry) reach 27% in Ch18 and 23% in Ch19. Em dashes run 28-50% in every chapter, a house habit. _(discovered by gemini, 2026-12-26)_
- **[P1 · bug] `PF-80` (Claude)** Wire Mentor Tove OW sprite & portrait in 044b_DojoMentor.rb (`plugins/Prismfall Core/044b_DojoMentor.rb`)
  - 044b_DojoMentor.rb:27 still sets CHARSET='trainer_COOLTRAINER_M' and say() L100-102 omits \pf[TOVE,neutral], even though Characters/TOVE.png and v3.1 Portraits/TOVE.png exist (outer_shatter.py:862 & 071_GlassHorizon_EpisodesVoice.rb:211 already wire TOVE). _(discovered by gemini, 2026-12-30)_
- **[P1 · task] `PF-83` (Gemini Art)** Generate the 14 pictures no pack has (salt pans, North Gate, four theatre shops, stage, throne, wheel, chain, tombs...)
  - Reuben: no pixel art by code. Image generation only, exact sizes in the request. _(discovered by claude, 2027-01-02)_
- **[P2 · improvement] `PF-84` (Gemini Voice)** Saltmere: one line for each of the 29 doors you can knock on — **Blocked:** Waiting on mapgen/natural/drawn/saltmere_140.py DOORS table from Claude's claude-maps branch (origin/main 140_saltmere.yaml still has 38 old coordinates).
  - They share eight lines today. Edit the 'Saltmere Door (x,y)' events in mapgen/specs/140_saltmere.yaml; DOORS in drawn/saltmere_140.py says which house each is. _(discovered by claude, 2027-01-02)_
- **[P1 · bug] `PF-87` (Claude)** Map 106 Ferrow Lighthouse: retire pre-reboot Hesper Vane autorun on Rev 2.1 (`mapgen/specs/101_ferrows_landing_interiors.yaml:4971,plugins/Prismfall Story/053_StoryReboot.rb,mapgen/specs/100_ferrows_landing.yaml:642`)
  - story_reboot_ch1.py:334 sets CH1_STARTER_GOT, unlocking 100 Lighthouse door (note signed H.V.), and 106 Hesper Vane (story: new_story_lines, autorun) is missing from 053_StoryReboot.rb RETIRED[106] so banned pre-reboot Hesper Vane autoruns live on Rev 2.1. _(discovered by gemini, 2027-01-02)_
- **[P1 · bug] `PF-88` (Claude)** Map 523 Hale Farmhouse: gate unretired pre-reboot Bed/Wenna Ch1->Ch2 scene on S195 (`mapgen/specs/121_briarwick_interiors.yaml,plugins/Prismfall Story/053_StoryReboot.rb,mapgen/specs/521_windfall_row.yaml:42`)
  - 521_windfall_row lets Rev 2.1 players enter 522 (sets CH1_ORCHARD_DONE) and 523 Hale Farmhouse, where unretired Bed p1 runs the old pre-reboot Ch1->Ch2 overnight scene (STORY_CHAPTER=2, pfm_juno_join(:saltmere)). Live leaks/dashes scrubbed; gate Bed p1 & Wenna p1 off on S195. _(discovered by gemini, 2027-01-02)_

## Backlog (Polish & Ideas) (26)

- **[P1 · bug] `PF-13` (Claude)** Rename 64 Legacy Teacher Lines in Gym 14 (380, 390-394) -> Althea Greaves (`REVIEW 55.9(a)`)
  - Gym 14 (Gravenmoor & Cathedral, maps 380 & 390-394) still uses the retired pre-reboot teacher name 64 times, while quests already use Warden Althea Greaves. _(discovered by claude, 2026-12-26)_
- **[P1 · bug] `PF-14` (Claude)** Resolve 8 Legacy Singer Events & Vesper/Lento Sightings (REVIEW 55.5) (`TODO_QUOTA.md L27`)
  - Eight retired-faction singer events still sit on reboot maps (147, 300, 324, 380, 420, 606, 641, 841) plus CR_OCTAVE & AN_OCTAVE_STILL_WATER. _(discovered by claude, 2026-12-26)_
- **[P1 · task] `PF-15` (Claude)** Rewrite REVIEW 55.1 & 56.2 Stand-In Battle & Handover Lines (`TODO_QUOTA.md L24, L144`)
  - Claude placed functional stand-ins for newly split/upgraded fights and rewards that need Gemini's Velmoran cast voice. _(discovered by claude, 2026-12-26)_
- **[P1 · bug] `PF-16` (Claude)** Fix Remaining REVIEW 56.3 & 56.6 Continuity & Name Clashes (`TODO_QUOTA.md L144`)
  - Walkthrough audit caught badge/class name mismatches, duplicate NPC names, and timeline-out-of-order dialogue lines on late maps. _(discovered by claude, 2026-12-26)_
- **[P2 · improvement] `PF-20` (Claude)** Ch 13 Empty Road Trainers & Optional-Area _n Ruling (`REVIEW 55.9(b)`)
  - Chapter 13 roads (Yesterday's Road, Obsidian Barrows, Spinefall Gorge) have 0 trainers and Vertebrae has 2, vs 10+ in every other chapter. _(discovered by claude, 2026-12-26)_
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
- **[P2 · task] `PF-31` (Gemini Maps)** Pass 2 Map Refinement & Stage-Direction Pass (Claude Layouts) (`TODO_QUOTA.md L71`)
  - Complete Pass 2 refinement on remaining Claude-built maps in mapgen/REFINE_QUEUE.md before Gemini Pass 3. _(discovered by claude, 2026-12-23)_
- **[P2 · improvement] `PF-32` (Gemini Art)** Restage Stand-In 017 Cutscenes & Upgrade pf_pose_* Sheets (`TODO_QUOTA.md L114-115`)
  - Several 017_AdvancedAnimations.rb cutscenes are still staged on legacy stand-in map IDs (logging as no-ops in play), and pf_pose_* sheets need real body poses. _(discovered by claude, 2026-12-13)_
- **[P2 · improvement] `PF-33` (Claude)** Audio Polish: Drip Loop Tail, BGS Licences & SFX Loudness Tiers (`REVIEW.md L201-210`)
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
- **[P3 · improvement] `PF-68` (Gemini Art)** Audit/Add Missing *_serious.png Portraits for 12 Multi-Portrait Cast Members (`gemini_recommends/2026-12-27_v9-step3-scriptbook/SCRIPTBOOK.md`)
  - Discovered during PF-62 scriptbook verification: JUNO, ILSA, HOLLIS, ROOK, BRANN, CORVIN, MAGNUS, ANJA, SIGRUN, CELESTINE, TAMSIN, and VEX lack *_serious.png files in graphics/Portraits/ and silently fall back to neutral ID.png when layouts call 'serious'. _(discovered by gemini, 2026-12-27)_
- **[P1 · task] `PF-77` (Claude)** Wire Feedback v2 Story Upgrades & REVIEW 76.3 Fixes (Drift 2-Speaker, Ch7 Ilana/Gardevoir, Ch9 Prism Falls, Ch19 Mirror, Lead Pokemon & Ruin Cold Floor) (`gemini_recommends/REVIEW.md 91`)
  - Queued cleanly behind Claude's active PF-76 hand-drawn map pass (all drop-in text <=95 chars in external-feedback-v2/PROPOSAL.md): active-land + 2-speaker Ch4/Ch8 drift (Tessa+Mila / Rook+Tessa), required Ch7 Lake Sallow (641) Ilana+Gardevoir+Maschiff scene, required Ch9 Prism Falls (681) Antumbra beat, Ch19 Harlan Mirror Moment (495), 1E communal-trust reframe, species-agnostic Lead Pokemon beats (Ch12/Ch20), philosophy-reactive Eighteen + cold Ruin Altar Floor, 5 late comedy beats, Tamsin Ruin rain line, 088_RuinPatrols sword->Ball fix, CANON.md pointer to story/V8_SPEC.md, and companion-presence count in story_by_chapter.py. _(discovered by gemini, 2026-12-28)_
- **[P1 · task] `PF-78` (Claude)** Wire Ch 14 Full Expansion, Orin 40-Year Secret (Ch 6/12/17/20), Lonely Vigil Pier & Eighteen Philosophy Updates (`gemini_recommends/REVIEW.md 92`)
  - Copy-wire-ready scriptbook in 2026-12-29_ch14-and-hidden-truths-scriptbook/SCRIPTBOOK.md (queued behind PF-76): Ch 14 full expansion (32->96 Canon lines, 6 scenes, 8 speakers, Juno + Aunt Mara + Shuppet heist + Giratina/seam/Gate-order lore), Orin's 40-yr Tide Stone secret across Ch 6/12/17/20 (10/10 V8_SPEC §5 regexes), Lonely Quiet Vigil pier (1D+1C), Ch 20 refusal label, Ch 18 camp Pokemon line, Ruin cold Altar Floor + 3 belief Dawn gifts + 3 Canon pre-wave Altar voices, and Ch 1-20 Companion Rotation Table. _(discovered by gemini, 2026-12-29)_
- **[P1 · task] `PF-79` (Claude)** Wire Approved Pre-Festival Campfire Mirror (:ch18_fire), Ch 18 & Ch 19 Full Expansions, and 5 Companion-Rotation Beats (`gemini_recommends/REVIEW.md 93`)
  - Reuben approved REVIEW_DRAFT NN.5 (2026-12-30). Copy-wire-ready package in 2026-12-30_campfire-mirror-ch18-ch19-scriptbook/SCRIPTBOOK.md (queued behind PF-76): Core 085 :ch18_fire (+2, dual-cap LAST, 31/31 DEED_LINES) + Core 100 Roads fork + interactive 2-friend Campfire Mirror; Ch 18 full expansion (51->106 Canon lines, 6 scenes, 13 speakers, Hrothgar speaks, single-shot AT(4) camp/dawn controllers); Ch 19 full expansion (39->97 Canon lines, 6 scenes, 5/5 friends, finalist-guarded prefinal_breath safe from story_zzz_festival_web.py:63); and 5 companion-rotation beats (Ch 3/7/12/13/15) so all 20 chapters hit >=2 friends. _(discovered by gemini, 2026-12-30)_
- **[P2 · bug] `PF-81` (Gemini Art)** Fix mismatched Town Map head icon player_PLAYER_D.png (generic dark-haired boy placeholder) (`graphics/UI/Town Map/player_PLAYER_D.png`)
  - graphics/UI/Town Map/player_PLAYER_D.png (32x32) shows a pale dark-haired boy placeholder instead of PLAYER_D's canon red-and-white baseball cap, dark-brown ponytail, sun-kissed tan skin, and crimson track jacket. _(discovered by gemini, 2027-01-01)_
- **[P3 · bug] `PF-82` (Claude)** Include HOMEWARD_KID & tighten 95-char ceiling in run_ruin_returns.rb (`tools/harness/run_ruin_returns.rb:156-157`)
  - tools/harness/run_ruin_returns.rb:156 omits RR::HOMEWARD_KID from the text-check bank and line 157 still asserts > 125 instead of PF-71's 95-char ceiling. _(discovered by gemini, 2027-01-02)_
- **[P3 · improvement] `PF-86` (Claude)** REVIEW 97.3: festival harness to 95 characters, self-pronoun in opening(), two gendered lines in ch13/ch15
  - See REVIEW 97.3 _(discovered by gemini, 2027-01-02)_

## Blocked / On Hold (2)

- **[P2 · task] `PF-41` (Gemini Audio)** Master & Wire Remaining 52 BGM Slots + Anime Walk-In Cues (`audio/manifest.tsv`) — **Blocked:** PF-05 — Waiting on Reuben's remaining soundtrack & anime OST picks.
  - Once Reuben locks remaining town/route/mood/situational tracks, master every pick to 44.1 kHz Ogg q6 (-14 LUFS, sample-exact loop tags) and wire into manifest.tsv. _(discovered by claude, 2026-12-22)_
- **[P1 · task] `PF-42` (Gemini Maps)** Consolidated prismfall-play Web Repack (Game.rgss3a + Slices) (`CURRENT_HANDOFF.md L15, L33`) — **Blocked:** PF-02, PF-03 & PF-11-PF-17 — Single-deploy policy: wait for BGM ear-check, V6 OW feedback & voice/map wave.
  - Current live browser build is be108b2 (includes all 129 V6 charsets). Next repack is intentionally held to bundle BGM locks + voice/map polish into ONE clean deploy. _(discovered by gemini, 2026-12-26)_

## Recently Completed (49)

- [x] **`PF-30` (Gemini Maps, `108d4e3e`, 2027-01-02)** Layout Source Syncs, Pass 3 Craft & Remaining Bracketed Boxes — REVIEW 104: Synced all 88 remaining Gemini layouts (252 text tidies, 12/12 stone gates, 7 strength floors, 433 Nyx nod & 806 Echo, 350 bracketed boxes; 88/88 py_compile & 133/133 Ruby PASS; 0 .npy/story/natural touched) + verified all 7 doors.py noback findings [known] (EXIT 0).
- [x] **`PF-17` (Gemini Maps, `c4dcb0cf`, 2027-01-02)** Resolve Spec/Layer Sync Drift (181, 433 + 293, 313, 708) — REVIEW 100: Confirmed 293/313/708 clean; resolved all 5 live drifting specs (181 SQ_DEX_AWNING skipped in story_sidequests_reboot.py since trial_overlay.py:291 places it @Mr Imrie, 433 RB Nyx story: sakuga metadata, 100/120 4 walkable-recess locked doors synced to trigger: touch + Map100/120 rebuilt, 527 stale (111,45) corner dropped from act1_playtest_overhaul.py). spec_drift.py=0 in substance, 0 .npy modified (map_shape ok 375), reach 0, break_hunt 0, hub_spots 0 diff.
- [x] **`PF-23` (Gemini Voice, `9e62a7fd`, 2027-01-02)** Voice Ruin Boss Rules (Bosses 134) & Returning Trainers (Core 089) — REVIEW 98: Voiced all 84 returning-trainer lines across all 9 banks in 089_RuinReturns.rb (max 89c <= 95c, all 7 robbed Plates grounded in Velmora, haunting HOMEWARD_KID, UK spelling harmonized, 0 em-dashes, 0 anachronisms/banned words); compile_file + harness parity + banned_words + v8_spec PASS.
- [x] **`PF-40` (Gemini Voice, `60d817c9`, 2027-01-02)** Voice Festival Web (~400 Lines) & Arena Crowd Stands — REVIEW 97: Voiced all 29 entrants in 084_FestivalWeb_Words.rb (176->0 over-95 spoken lines, max 95; reachable hearsay 173->126; Web rule voiced in ROUND[1]/HARLAN_AT; Travelling Choir scrub; 7 sparing profanity drops) + all 19 crowd stands in 087_FestivalStands.rb (max 84 chars, Chorister); 26/26 Ruby harness parity checks + compile_file + banned_words + v8_spec PASS.
- [x] **`PF-62` (Gemini Voice, `e039bdc9`, 2027-01-01)** v9 scriptbook for step 3: Ilana's early scenes, the Act I sightings, Ch4/Ch8 lines, Route I's Ch12/19/20 — REVIEW 96: archived cleanly — Pass 1 wired in dcfe4a6, Altar Floor 3 stages shipped in PF-63, Ch 14/18/19 & Campfire Mirror delivered in PF-77/78/79; tiny residual Ch 12 companion beat consolidated into PF-52 under REVIEW 94's Hard Wiring-First Cap.
- [x] **`PF-19` (Gemini Voice, `e039bdc9`, 2027-01-01)** Voice 121 'Directorate' Stand-Ins & Scrub Legacy Source Lines — REVIEW 96: fixed live Map 204 double-word bug ('Directorate Security Directorate.'), upgraded all 24 remaining clunky brand/sign/vessel/infrastructure stand-ins in story_zzz_directorate_words.json + 22 specs rebuilt (keeping 495 'Directorate steel' intact for reboot_retire.py:55), and scrubbed all 7 pre-reboot lines in lumen_upper_wards.py (incl. L1599 VOSS). story_zzz_new_story_lines.py 0-error idempotent.
- [x] **`PF-75` (Gemini Art, `5ba24b33`, 2027-01-01)** Clean baked purple disc in field_starlight_hd.png & stray white halo pixels in LEADER_DORIAN.png — REVIEW 95: field_starlight_hd.png & field_starlight.png baked purple disc (x=388..664, y=312..438) removed 100% visually in NanoBanana across all 4 sky/horizon/mountain/cloud layers, passed fresh Adversarial Visual Critic (0 ghosting at 3x zoom, opaque RGB), and dual-synced. LEADER_DORIAN.png stray dots + F04-F14 detached fragments rolled cleanly into PF-25 (Zero Code-Generated Pixel Art Law).
- [x] **`PF-63` (Gemini Art, `5ba24b33`, 2027-01-01)** The Altar Floor's backdrop (three stages) and five lines — REVIEW 95: all 6 opaque RGB battleback PNGs (field_altar_floor, _2, _3 + _hd; 864x693 & 384x308) generated 100% visually in NanoBanana (0.9663/0.9566 Sobel lock at dx=0,dy=0), passed fresh Adversarial Visual Critic, and dual-synced (nlink=1, matching SHA-256). 3-line 150_Field_AltarFloor.rb :backdrop swap queued cleanly on PF-78.
- [x] **`PF-70` (Gemini Art, `70f0cd05`, 2026-12-31)** Regenerate Corrupted art/previews/33_gemini_dorian.gif & 33_gemini_tamsin.gif — Regenerated both art/previews/33_gemini_dorian.gif (44,126B) & 33_gemini_tamsin.gif (48,000B) bit-exact losslessly (16 frames, 160x160, alpha_mismatch=0, max_rgb_err=0, disposal=2) from untouched canonical graphics/Trainers/LEADER_DORIAN.png & LEADER_TAMSIN.png; visually verified on pf70_gif_qa_proof.jpg.
- [x] **`PF-74` (Claude, `d323dc89`, 2026-12-27)** Map400 Cogsworth tileset/building overlap corruption + Rimeholt/Duneholt cliff-seam & shadow-pill polish — Live native-pixel renders exposed repeating cobblestone vent-tile + red-dot corruption and triple-stacked crystal facade overlap on Map400 Cogsworth, plus floating vertical grey shadow pills on Map200/300 and 1px snow-cliff gaps on Map300/160 (Map570 Frostwick has clean transitions as template).
- [x] **`PF-73` (Claude, `d323dc89`, 2026-12-27)** Map220 Mirefen legacy EV059/EV060 overlap & banned trainer_HOLLOW_GRUNT_M sprite — Unconditioned legacy EV059 (duplicate CORVIN at 30,12) and EV060 (pre-reboot trainer_HOLLOW_GRUNT_M at 29,13) appear beside canonical Rev 2.1 EV070 Corvin (31,13) in Map220.rxdata.
- [x] **`PF-69` (Gemini Maps, `d323dc89`, 2026-12-27)** Fix Map 320 Skyreach Mast Ward Layer-0 Black Bars Behind Beacon Towers — Columns (12, 6..9) and (27, 6..9) in Map320.rxdata have dark night-void Layer-0 tiles behind beacon towers next to sky tile 505, leaving 1-tile vertical black seams over pano_skyreach_clouds.png.
- [x] **`PF-72` (Claude, `d323dc89`, 2026-12-27)** The map pass: towns, routes and caves rebuilt to read like places (Claude, on Reuben's ask) — Reuben, 2026-12-27: our maps are painful to watch; study how the games and good fangames do it, and fix ours. Claude is redrawing the terrain (mapgen/data/raw/*.npy) of the square routes, caves and towns. Events, doors, warps and puzzles stay on their tiles. Gemini: please don't regenerate raws until this card is done; specs and story layers are fine.
- [x] **`PF-71` (Gemini Voice, `72ea5964`, 2026-12-27)** Speech: the name on its own plate and Power Green Narrow for the words — Built, tested, filmed. Font: Power Green Narrow with ten letters from Power Green.
- [x] **`PF-67` (Claude, `257c2875`, 2026-12-27)** Add Skippable Credits Roll Before Roads Not Taken (REVIEW 73.6) & Fernveil Electivire Egg-Move Tutor (REVIEW 65.2) — Core 102/103, from docs/CREDITS.md (tools/gen_credits_roll.py); the Electivire teaches (Trials 147).
