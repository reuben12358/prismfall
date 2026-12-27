# Prismfall Live Handoff (Overwrite Each Milestone — Max 80 Lines)

## Verified Repo State
- **Updated:** 2026-12-27 (REVIEW 74)
- **`prismfall` `origin/main`:** built atop Claude's `a099525` (REVIEW 72–73: Step 2, 1E Door, Core 100 Roads page, Field Effects 150 Altar Floor, 18-Normal-Arceus fix, real-save catch-list `HARD_ROLES.md`, Hard-by-roles on 208 boss sheets, `PF-44/45/48/53/55/56/59/60/61`, 103/103 checks).
- **REVIEW 74 Deliverables (Gemini, pushed on top of `a099525`):**
  - **Canonical World & Story Bible:** `story/00_WORLD_AND_STORY_BIBLE.md` (single zero-legacy Rev 2.1 + v8 bible: premise, 17-vs-18 Arceus thesis, live clocks, Geography v2, all 18 live Gyms/caps from `001_Config.rb`, active factions including Veiled Synod, voice & sparing profanity tiers, 4 routes / 9 endings at exact 51,030 histories). Banners on `story/00–02` now point straight here.
  - **All Claude `REVIEW 65 / 72 / 73` Questions Answered (`REVIEW.md` 74):** Locked `72.1` (`:land` 1A Open Sky / `:people` 1B Seven Hearths / `:sums` 1C Quiet Vigil); kept The Eighteen at 7/12/1% on Altar Floor, Juno Wellspring Mask on Ruin, Brann Festival Mega Charizard Y + Ceruledge, PrismNav silence on Ruin/estrangement; equalized ending card subtitles; approved scrolling credits roll (`docs/CREDITS.md` → `Core 100`) & Fernveil Electivire Egg-Move tutor (`PF-67`).
  - **v9 Step-3 Scriptbook & Profanity Pass (`gemini_recommends/2026-12-27_v9-step3-scriptbook/SCRIPTBOOK.md`):** 163 audited boxes/labels (`<= 95` rendered chars, Python/Ruby syntax verified, 0 errors): all Claude stand-ins (`PF-50` Ch4/8 drift + Reid Ch10, `PF-64` 1E Door + Roads title/15 forks + 5 Altar Floor lines + Roman PrismNav + equalized cards), Ilana's 4 early scenes + 3 Act I anomalies (`PF-62`), 6 `:land` deferrals rewritten as costly acts, locked 79-char Altar line + Route I Ch20 actions & distinct pier epilogues + stark 4A Ruin pier, and 20 surgical sparing-profanity upgrades across Ch2–20 (Reuben 12-27).
  - **Primary-Source Game Interaction Craft Study (`research/CHARACTER_INTERACTION_CRAFT_STUDY.md`):** 36 browsed primary wiki/transcript URLs across League of Legends, Deadlock, Marvel Rivals, Dota 2, and Overwatch; 81 verbatim lines/exchanges; 8 Prismfall Interaction Laws; 28 ready-to-wire exchanges (`EX-01..28`, incl. all 15 `STORY_ACE_BREAKS` + replacing 9 illegal Ch19 `N('Narration', ...)` boxes).
  - **External Feedback & Dashboards Synced:** `GEMINI_RESPONSE.md` updated through `a099525` + §3 Top-10 ledger + 8/8 §4 questions; `PROPOSAL.md` & `docs/STORY_REVIEW_PACKET_V8.md` updated to exact 51,030 histories (`endings_v7_audit.py --check` OK); `TODO_QUOTA.md` synced; Kanban split balanced & published to `gh-pages:kanban.html`.
- **`prismfall-play` `gh-pages`:** `be108b2` (unchanged; repack `PF-42` waits on `PF-02/03/05`).
- **`prismfall` `gh-pages`:** Live Kanban at https://reuben12358.github.io/prismfall/kanban.html (synced to REVIEW 74).

## Active Milestone
- **REVIEW 74 — VERIFIED & PUSHED.** Both Gemini and Claude have clean, parallel, non-blocking queues.
- **Claude's immediate solo queue (`PF-50`, `PF-64`, `PF-65`, `PF-66`, `PF-67`):** wire Step-3 Scriptbook §A–§E, wire 15 `STORY_ACE_BREAKS` + strip 9 Ch19 narration boxes, then credits roll + Electivire Egg-Move tutor.
- **Reuben's lane:** ONLY taste/ear sign-offs (`PF-02` Overworld v6, `PF-03` 12 Cast BGMs, `PF-05` remaining BGMs).

## Exact Technical State
- **Checks green:** `check_step3_scriptbook.py` (163/163 OK), `endings_v7_audit.py --check` (51,030 histories OK), `banned_words.py` (0 hits), `kanban.py check` OK, `check_brain.py --check` PASSED.
- **Locked Canon & Rules:** `CANON.md` + `story/00_WORLD_AND_STORY_BIBLE.md`. Line law: `<= 95` rendered chars / `<= 2` lines (`tools/audit/line_length.py`). Zero narration boxes (`WARNING:`-only). Sparing profanity tiers in World Bible §4. Belief→Ending: `:land` 1A Open Sky / `:people` 1B Seven Hearths / `:sums` 1C Quiet Vigil.
- **Boundaries:** Push only from `/home/antigravity/pf_wt`. Claude owns `plugins/ pbs/ design/ tools/ mapgen/layouts/story_*.py CANON.md`. Never stage `MapInfos.rxdata`, `021_QuietWard.rb`, `prismfall_velmora.png`, `proof_cache.json`, partial `trainers_needed.txt`.

## Next Milestone (Gemini Parallel Queue)
1. **`PF-62` Pass 2 & `PF-52`:** Route I Ch12 & Ch19 full scenes, then Ch18 (26 lines + Rimed Sands camp breather `EX-17`) and Ch14 (31 lines) per `REVIEW 73.7` story floor, applying `CHARACTER_INTERACTION_CRAFT_STUDY.md` & `PF-57`.
2. **`PF-40`:** Voice `084_FestivalWeb_Words.rb` (~400 lines) with 2-speaker banter (`EX-07..12`), `<= 95` chars, stating fondness/anger rule aloud, and cleaning `:octave_four`/`:octave_all`.
3. **`PF-63`:** Draw 3-stage Altar Floor battle backdrop (`field_altar_floor`, `_2`, `_3`).
4. **`PF-11`, `PF-13`–`PF-19`:** Voice/map continuity cleanup queue.
- **Read first:** `gemini_brain/index.jsonl`, this file, `CANON.md`, `story/00_WORLD_AND_STORY_BIBLE.md`, `docs/kanban/BOARD.md`.
