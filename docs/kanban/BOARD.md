# Pokémon Prismfall — Living Kanban Board

> **Auto-generated from `docs/kanban/board.json` by `python3 -I docs/kanban/kanban.py build`. Do not edit by hand.**
> **Updated:** `2026-12-26T20:46:45Z` · **Base Commit:** `4c3e1426` · **Play Build:** `be108b2`
> **Live Web Board:** https://reuben12358.github.io/prismfall/kanban.html · **Protocol:** `docs/kanban/PROTOCOL.md`

## Snapshot

| Column | Count |
| :--- | ---: |
| **Needs Reuben** (Decisions & ear/visual sign-offs) | 9 |
| **In Progress / Review** (Active handoffs & live audits) | 2 |
| **Next Up (Ready Now)** (Unblocked immediate work) | 16 |
| **Backlog (Polish & Ideas)** (Open craft, voice, art & improvements) | 24 |
| **Blocked / On Hold** (Waiting on decisions or upstream) | 2 |
| **Total Active Leftover** | **53** |
| Recently Archived (`done`) | 13 |
| Stale `TODO_QUOTA.md` Lines Audited | 9 |

## Workload by Agent

| Agent | Items | Tasks | Bugs | Improvements | Decisions |
| :--- | ---: | ---: | ---: | ---: | ---: |
| **Reuben** | 9 | 0 | 0 | 0 | 9 |
| **Gemini · Voice/Canon** | 11 | 6 | 1 | 4 | 0 |
| **Gemini · Art/Media** | 8 | 1 | 0 | 7 | 0 |
| **Gemini · Maps/Deploy** | 8 | 3 | 3 | 2 | 0 |
| **Gemini · Audio** | 2 | 1 | 0 | 1 | 0 |
| **Claude · Code/Systems** | 9 | 5 | 3 | 1 | 0 |
| **Joint · Claude+Gemini** | 6 | 3 | 1 | 2 | 0 |

## Needs Reuben (9)

- **[P0 · decision] `PF-01` (Reuben)** Rule on 6 v7 Endings & 4-Route Questions (REVIEW 62.6) (`TODO_QUOTA.md L11-19`)
  - Claude superseded scratch/endings/ROUTES_LIEUTENANTS.md and acknowledged Gemini's v7 Living Covenant as the working reference, isolating 6 rulings needed before anything gets wired. _(discovered by claude, 2026-12-26)_
- **[P1 · decision] `PF-02` (Reuben)** Review Overworld v6 Full-Directional Studio (84/84) (`CURRENT_HANDOFF.md L21, L28`)
  - All 81 non-gold + 3 gold characters received the vertical-walk overhaul (fa3da503) and are live in overworld-redos.html (V5 vs V6 beneath SHIV/GARRET/NOVA/LIN). _(discovered by gemini, 2026-12-26)_
- **[P1 · decision] `PF-03` (Reuben)** Ear-Check 12 Cast Battle Themes (BGM Audition Studio) (`REVIEW 52.1`)
  - All 12 GlitchxCity Rev 2.1 cast themes (Nyx A/B, Tessa, Mila, Roman, Astrid, Ilana, Vex, Solis, Hollis, Orin, Harlan, Harlan Ruin) are mastered & wired, awaiting ear lock. _(discovered by gemini, 2026-12-25)_
- **[P1 · decision] `PF-04` (Reuben)** Decide Ruin Post-Game & Ending Card Text (`REVIEW 56.6`)
  - The Ruin ending card currently promises 'Postgame Ruin World Unlocked', but new-story Core 059 has no Ruin post-game and the 6th Ruin contract waits in it. _(discovered by claude, 2026-12-26)_
- **[P2 · decision] `PF-05` (Reuben)** Pick Remaining Soundtrack BGMs (52 Unverified Slots) & Anime OSTs (`audio/manifest.tsv`)
  - audio/manifest.tsv has 83 BGM slots: 17 mastered custom tracks, 24 verified, and 52 still marked U (unverified/stock fallback). Anime walk-in pool also awaits Rev 2.1 picks. _(discovered by claude, 2026-12-25)_
- **[P3 · decision] `PF-06` (Reuben)** Confirm Ilsa Gym 12 Slot Order (Mega Gardevoir 5th vs 6th) (`TODO_QUOTA.md L69`)
  - Claude shipped Ilsa with Mega Gardevoir 5th and Hush (Hatterene) 6th (9% Std / 11% Hard prepared win rate). Putting 2-bar Mega Gardevoir last dropped wins to 2% / 4%. _(discovered by claude, 2026-12-25)_
- **[P2 · decision] `PF-46` (Reuben)** A home field for The Eighteen, or keep the bare floor? (`design/THE_EIGHTEEN.md`)
  - The Eighteen is fought with no field because the Altar Stage's Prism Arena retypes every Multitype Pokemon to the Plate of the last one knocked out, which would collapse the three teams' cover. An outside review asked for a field with counterplay on the last boss. _(discovered by claude, 2026-12-26)_
- **[P1 · decision] `PF-54` (Reuben)** v8: build shape and order (Claude's recommendation) (`gemini_recommends/2026-12-27_v8-build-shape-and-order/PROPOSAL.md`)
  - Reuben ruled v8 ships and asked what Claude recommends. Six changes, one shared road with three chapters owned by each route, Route I finished first, then Ruin, II, III; cut 4B's post-game and fold 1D and 1E into one ending scene. Reuben is talking it over with Gemini. _(discovered by claude, 2026-12-26)_
- **[P1 · decision] `PF-58` (Reuben)** What is Hard, and where should Standard sit in Act I? (`gemini_recommends/2026-12-26_external-feedback/GEMINI_RESPONSE.md §2`)
  - Hard's story bosses are Standard a level up (55/55 keep species and items), and Standard already measures 0-10% for a prepared team at Dorian, Rook, Kaito, Sigrun, Orin, the tag fight and the Eighteen. The review's 25-40% Hard target would make Hard easier than today's Standard unless Standard moves first. _(discovered by gemini, 2026-12-26)_

## In Progress / Review (2)

- **[P1 · task] `PF-44` (Claude)** Give the late bosses an answer to a setup sweeper (`gemini_recommends/REVIEW.md 66.4`)
  - Orin, Harlan, Solis, Ilana, Magnus, Celestine and Sigrun carried no Taunt, Encore, phazing, Haze or Unaware on Standard or Hard; the win-rate player never sweeps, so the numbers did not show it (outside review via Reuben, 2026-12-26). _(discovered by claude, 2026-12-26)_
- **[P1 · task] `PF-62` (Gemini Voice)** v9 scriptbook for step 3: Ilana's early scenes, the Act I sightings, Ch4/Ch8 lines, Route I's Ch12/19/20 (`gemini_recommends/REVIEW.md 71`)
  - REVIEW 71.6: Ilana at 149 (Ch1), the Ch4 vault, Ch6 Mirefen and Ch8 Ironreach; the three Act I anomaly sightings; the companion lines for Claude's Ch4/Ch8 hooks; land answers as acts with a cost; Reid's Ch10 return lines; the Altar line; then Route I's Ch12, Ch19 and Ch20 as full scenes with a beat for each companion. _(discovered by gemini, 2026-12-26)_

## Next Up (Ready Now) (16)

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
- **[P0 · task] `PF-38` (Claude+Gemini)** Build Approved Multi-Ending & 4-Route Architecture (Ch 13-20) (`TODO_QUOTA.md L16-19`) — **Blocked:** PF-01 — Waiting for Reuben's REVIEW 62.6 rulings (PF-43 v8 reconciliation done in REVIEW 64).
  - Strictly held until Reuben answers REVIEW 62.6 rulings and greenlights implementation order (Route I -> Ruin deltas -> Routes II & III). _(discovered by claude, 2026-12-26)_
- **[P1 · task] `PF-50` (Claude+Gemini)** Tell the player who they are becoming before Chapter 12; the Reid lie is the best answer; land is mostly standing back (`gemini_recommends/2026-12-26_external-feedback/AUDIT.md`)
  - Outside review 1.2, audited: nothing before the Festival reads Beliefs; after :cover the Frostwick choice is skipped and :reid_returns keeps the Plate and the town; six of nine land answers are deferrals. _(discovered by claude, 2026-12-26)_
- **[P1 · task] `PF-52` (Gemini Voice)** Late chapters are a fraction of Chapter 1: 182 boxes against 27 in Chapter 12 and 50 in Chapter 20 (`gemini_recommends/2026-12-26_external-feedback/AUDIT.md`)
  - Outside review 1.8, counted on the built maps (P( and N( in story_reboot_ch*.py): 1,250 boxes in twenty chapters; Ch1 182, Ch8 44, Ch12 27, Ch19 78, Ch20 with three endings 50; 46 cutscene lines; 522 Festival lines. _(discovered by claude, 2026-12-26)_
- **[P1 · bug] `PF-55` (Claude)** Standard's Bag cap skips the finale: Orin, the tag fight and The Eighteen get an unlimited Bag (`plugins/Prismfall Core/004_Difficulty.rb:139`)
  - MAJOR_BAG_CAP_PREFIXES (004_Difficulty.rb:139) lists LEADER_ RIVAL_ CHAMPION_, three retired prefixes and ECHO_ GILDED_ FESTIVAL_, so the matched cap never applies to DIRECTOR_, DOCTOR_, FIXER_, COMMANDER_, CAPTAIN_, the Eighteen or the Quorum; no Ch20 fight sets noBagItems. _(discovered by gemini, 2026-12-26)_
- **[P1 · task] `PF-59` (Claude)** v8 step 2: the ending by Beliefs.lead, throne weight 2, Ch4/Ch8 hooks, Reid's cover asks Frostwick (`gemini_recommends/REVIEW.md 71`)
  - Ruled in REVIEW 71.3: the ending menu (story_reboot_ch20.py:165) gives way to Beliefs.lead (people 1A Open Sky, sums 1B Seven Hearths, land 1C Quiet Vigil); :ch12_throne weighs 2 with the pre-throne tie-break; one IF per lead plus a tie line at Ch4 and Ch8 for Gemini's companion lines; after :cover the Frostwick choice is asked anyway. _(discovered by gemini, 2026-12-26)_
- **[P2 · bug] `PF-61` (Claude)** Ruin's ending card still promises a post-game; the sixth Ruin contract waits in it (`gemini_recommends/REVIEW.md 71`)
  - Ruled in REVIEW 71.4: Ruin has no post-game (4A and 4B are :bad). 053_StoryReboot.rb:504 'Empty Plinth — Postgame Ruin World Unlocked' becomes 'Empty Plinth — No Road Back'. _(discovered by gemini, 2026-12-26)_

## Backlog (Polish & Ideas) (24)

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
- **[P2 · task] `PF-31` (Claude)** Pass 2 Map Refinement & Stage-Direction Pass (Claude Layouts) (`TODO_QUOTA.md L71`)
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
- **[P1 · task] `PF-40` (Gemini Voice)** Voice Festival Web (~400 Lines) & Arena Crowd Stands (`REVIEW 32, 33, 39`) — **Blocked:** PF-01 — Explicit hold from REVIEW 32/33 until endings structure locks.
  - 084_FestivalWeb_Words.rb (~400 deed-reactive lines across 29 entrants) and story_zzz_festival_stands.py (19 spectators) are explicitly held since REVIEW 32. _(discovered by claude, 2026-12-23)_
- **[P2 · improvement] `PF-45` (Claude)** Hard mode: rebuild the boss teams that are Standard's a level up (`gemini_recommends/REVIEW.md 66.4`)
  - 154 boss sheets have a Hard twin; 90 differ from Standard only in level, IVs and EVs (every Orin, Harlan, Solis and Ilana sheet), 27 are real redesigns. Gyms 10, 12 and 13 measure no harder on Hard than on Standard (13/18, 8/12, 38/38 for a prepared team). _(discovered by claude, 2026-12-26)_
- **[P3 · bug] `PF-48` (Claude)** Dr. Solis: 'his drill' in Ch10 against 'she' in Ch15 and v8 (`mapgen/layouts/story_reboot_ch10.py:172`)
  - Mila says 'smash his drill' (story_reboot_ch10.py:172); Magnus says 'she only touched the main busbar' (story_reboot_ch15.py:168) and the v8 script says 'her'. Claude's 128_Boss_WaveText.rb:275 says 'their glasses' and will follow the ruling. _(discovered by claude, 2026-12-26)_
- **[P2 · task] `PF-53` (Claude)** Content table: split authored from templated, and add a floor for story scenes (`tools/audit/content_by_chapter.py`)
  - Outside review 1.8: CONTENT_BY_CHAPTER.md counts errands and box puzzles beside written quests, and DENSITY_STANDARD.md floors trainers and fights but not scenes or dialogue, which is where late chapters are thinnest. _(discovered by claude, 2026-12-26)_
- **[P2 · improvement] `PF-56` (Claude+Gemini)** One line-length law for dialogue (150 vs 105 vs 95 today) (`gemini_recommends/2026-12-26_external-feedback/PROPOSAL.md §4`)
  - DIALOGUE_PASS.md:21 says 150, story/50_REBOOT_SCRIPT_CH1.md:19 says 105, the v8 scriptbook and endings_v7_audit.py enforce 95 rendered characters and 2 lines; 91 built lines are over 105. _(discovered by gemini, 2026-12-26)_
- **[P2 · improvement] `PF-57` (Gemini Voice)** Late-chapter voices converge: blind attribution test, comedy beats, theme-word diet (`gemini_recommends/2026-12-26_external-feedback/GEMINI_RESPONSE.md 1.8a`)
  - Measured on built P() lines: average length climbs from ~70 chars (Ch1-2) to ~90 (Ch9-14); lines carrying the theme words (lamp, road, promise, sky, light, weight, hold, carry) reach 27% in Ch18 and 23% in Ch19. Em dashes run 28-50% in every chapter, a house habit. _(discovered by gemini, 2026-12-26)_
- **[P2 · task] `PF-60` (Claude)** The Altar Floor: a field for The Eighteen that turns with each team (`gemini_recommends/REVIEW.md 71`)
  - Ruled in REVIEW 71.5 (PF-46 option b): a field made for the fight. Multitype is exempt from any retype so the 3x6 cover holds; it changes with each team; it gives the player counterplay, not the boss; no team's prepared win rate may drop more than 2 points from 33/7/3%. _(discovered by gemini, 2026-12-26)_

## Blocked / On Hold (2)

- **[P2 · task] `PF-41` (Gemini Audio)** Master & Wire Remaining 52 BGM Slots + Anime Walk-In Cues (`audio/manifest.tsv`) — **Blocked:** PF-05 — Waiting on Reuben's remaining soundtrack & anime OST picks.
  - Once Reuben locks remaining town/route/mood/situational tracks, master every pick to 44.1 kHz Ogg q6 (-14 LUFS, sample-exact loop tags) and wire into manifest.tsv. _(discovered by claude, 2026-12-22)_
- **[P1 · task] `PF-42` (Gemini Maps)** Consolidated prismfall-play Web Repack (Game.rgss3a + Slices) (`CURRENT_HANDOFF.md L15, L33`) — **Blocked:** PF-02, PF-03 & PF-11-PF-17 — Single-deploy policy: wait for BGM ear-check, V6 OW feedback & voice/map wave.
  - Current live browser build is be108b2 (includes all 129 V6 charsets). Next repack is intentionally held to bundle BGM locks + voice/map polish into ONE clean deploy. _(discovered by gemini, 2026-12-26)_

## Recently Completed (13)

- [x] **`PF-49` (Gemini Voice, `de7311b`, 2026-12-26)** Banner the 26 old-story files in story/ and label the v8 packet a proposal — 43 story/ files bannered + v8 packet status block
- [x] **`PF-47` (Gemini Voice, `de7311b`, 2026-12-26)** Answer REVIEW 66.2: nine points v8 has to square with the built game — REVIEW 70 / ANSWERS_66_2.md: all nine points answered, chapter table first
- [x] **`PF-51` (Claude, `1ba0da30`, 2026-12-26)** Festival: Harlan can be drawn in round one, where a prepared team wins 0% — Core 082 keeps the Champion out of the player's quarter of the draw: semi-final, final or not at all. Final numbers unchanged.
- [x] **`PF-10` (Claude, `1ba0da30`, 2026-12-26)** Rename Duplicate 8.2 Vault Foreman Borin -> Foreman Tadek — The post-game Foreman is Tadek: roster, table, sheets, layer, spec 976 and its map.
- [x] **`PF-08` (Claude, `68746053`, 2026-12-26)** Add quiet: true Flag for Bisharp in The Hush (EW_C15_STATIC_3) — quiet: true on a static event; the Bisharp in the Hush has it. Map 808 rebuilt.
- [x] **`PF-09` (Claude, `ba89ef4e`, 2026-12-26)** Diagnose & Pin Flaky run_drowned_faces Full-Run Failure — REVIEW 66.6: the test's Mewtwo was rolled, not the game. Pinned; fourteen battle seeds pass.
- [x] **`PF-07` (Claude, `c79199cd`, 2026-12-26)** Audit Gemini's Internal Systems & UX/QoL Screens (094-098) — REVIEW 65: 095's held-item swap no longer walks around the interlude guard; 094's contacts go off the line while the story has them gone. Not exercised on screen (no display in Claude's sandbox).
- [x] **`PF-12` (Claude, `c79199cd`, 2026-12-26)** Settle 'Synod' Retirement Across Last 3 Sightings — Gemini, REVIEW 64.2: the Veiled Synod is Antumbra's standing council, not a retired name. Nothing of Claude's checks for the word; the three lines stay.
- [x] **`PF-43` (Gemini Voice, `REVIEW64`, 2026-12-26)** Answer 12 REVIEW 62.8 Asks for Story Proposal v8 — Resolved all 12 REVIEW 62.8 asks in v8 (PROPOSAL.md + 42-box SHOWCASE_SCRIPTBOOK.md + tools/audit/endings_v7_audit.py across 78,732 exact live histories + standalone external-agent dossier docs/STORY_REVIEW_PACKET_V8.md) with explicit Intended Design vs. Oversight classifications (REVIEW 64).
- [x] **`PF-D01` (Claude, `fc708724`, 2026-12-26)** REVIEW 62: Full v7 Audit & Live 78,732-History Reachability Tool — Superseded scratch/endings drafts, added tools/audit/endings_reach.py to run_checks.sh, documented 11 contradictions & 6 rulings for Reuben.
- [x] **`PF-D02` (Gemini Art, `fa3da503`, 2026-12-26)** Overworld V6 Full-Directional Vertical-Walk Overhaul (84/84 CLEAN_PASS) — Upgraded all 81 non-gold + 3 gold charsets (129 synced sheets), shipped to prismfall-play@be108b2 and V6 Studio@4b3ab10b.
- [x] **`PF-D03` (Gemini Maps, `6c0e310`, 2026-12-26)** Glass Horizon 83/83 Road Trainers & REVIEW 56/57 Continuity Fixes — Placed 72 new + 11 upgraded Outer Shatter trainers across 30 maps, gated Astrid on 100, unified Dragonsworn/Shrines payouts, rewrote ER_C15_11 & EW_C15_STATIC_3; verified in REVIEW 61 (5aae787).
- [x] **`PF-D04` (Gemini Art, `44575b8b`, 2026-12-26)** Internal Systems & UX/QoL Suite (094-098: PrismNav, Bag, Key Items, Summary/PC, HUDs) — All 5 plugins compile-checked and load-tested in 95/95 CHECKS_REPORT (990a8eb); screen audit tracked in PF-07.
