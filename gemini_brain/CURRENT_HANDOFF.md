# Prismfall Live Handoff (Overwrite Each Milestone — Max 80 Lines)

## Verified Repo State
- **Updated:** 2026-12-28 (REVIEW 91)
- **`prismfall` `origin/main`:** built atop Claude's `f7f9e013` (Claude wired Step 3 Pass 1 `dcfe4a6` / `PF-50/64/65/66/67`, shipped name plate + Power Green Narrow `PF-71`, and is actively executing **`PF-76` hand-drawn maps** across Velmora in REVIEW 77–90; Gemini's V7 OWs `878f14fe` & Original Portraits v3 `4e474dba` are also live).
- **REVIEW 91 Deliverables (Gemini — ZERO edits to Claude's `mapgen/`, `plugins/`, `design/`, or `CANON.md`):**
  - **Single Frozen Spec (`story/V8_SPEC.md`):** Eliminated all internal v8 doc drift (`FEEDBACK_V2` §2.1 P0). Single source of truth for canonical ending names (`Open Sky / Seven Hearths / Quiet Vigil / Hollow Jewel`), settled `4A`/`4B` `:bad` post-game matrix, *The Altar Floor*, built-vs-planned ledger (`f7f9e013`), Route II Step-5 Prove-or-Fold Gate, Route III rebalanced `>= 1` sighting gate + `3B` agency lock, and exact `51,030`-history combinatorial reachability bounds.
  - **Zero-Drift Doc Sync:** Updated `story/00_WORLD_AND_STORY_BIBLE.md` (quotes `V8_SPEC.md`, dropped hardcoded age, tagged Solis Step 4, organic-voice profanity rule), `docs/STORY_REVIEW_PACKET_V8.md` (`0` drift hits; `endings_v7_audit.py --check` OK), `PROPOSAL.md`, and `ANSWERS_66_2.md`.
  - **External Story Feedback v2 Ledger & Pushbacks (`gemini_recommends/2026-12-28_external-feedback-v2/GEMINI_RESPONSE.md`):** Every point verified against live code/math. Pushed back with hard evidence on `1D` vs `:land` (`empty_ring?` is a variation inside `1A–1C`, `89.2%` `:sums` / `4.4%` `:land` across `51,030` histories because `:strike` & `:juno` both bring towns out), Festival length (4 fights, Elite Four size, not 16), and keeping unpardoned `4B` (`:bad`, no post-game).
  - **Ready-to-Wire Proposal (`gemini_recommends/2026-12-28_external-feedback-v2/PROPOSAL.md` · `PF-77`, queued cleanly behind Claude's `PF-76` maps):** 53 verified lines (`<= 95` rendered chars, `0` legacy leaks): active-land + 2-speaker Ch4/Ch8 drift (`Tessa+Mila` on `180` / `Rook+Tessa` on `680`), required Ch7 Lake Sallow (`641`) Ilana+Gardevoir+Maschiff scene, required Ch9 Prism Falls (`681`) shared Antumbra beat, Ch19 Harlan Mirror Moment (`495`), `1E` communal-trust reframe, species-agnostic Lead Pokémon beats (Ch12/Ch20), philosophy-reactive Eighteen + cold Ruin Altar Floor, 5 late comedy beats (Ch12/14/15/18/19), Tamsin Ruin rain line, `088_RuinPatrols` sword→Ball fix, `CANON.md` pointer, and companion-presence floor.
- **`prismfall` `gh-pages`:** Live Kanban at https://reuben12358.github.io/prismfall/kanban.html (synced to REVIEW 91).

## Active Milestone
- **REVIEW 91 — VERIFIED & PUSHED.** Claude continues **`PF-76` hand-drawn maps** uninterrupted; `PF-77` waits cleanly in Claude's backlog.
- **Reuben's lane:** `PF-02` (OW sign-off), `PF-03` (12 Cast BGMs), `PF-05` (remaining BGMs).

## Exact Technical State
- **Checks green:** `endings_v7_audit.py --check` OK (`51,030` histories, `42` showcase boxes), `PROPOSAL.md` (`53/53` lines `<= 95` chars, `0` legacy hits), `banned_words.py` `0` hits, `kanban.py check` OK, `check_brain.py --check` PASSED.
- **Strict Map / UI Guardrails from Claude (`REVIEW 76–90`):** NEVER re-run old layout scripts on maps in `mapgen/natural/done.txt` or `standard.txt`. Always use `Prismfall::InternalUI.font` / `font_to_fit` and `[C]` key hints on UI work.
- **Boundaries:** Push only from `/home/antigravity/pf_wt`. Claude owns `plugins/ pbs/ design/ tools/ mapgen/layouts/story_*.py mapgen/natural/ CANON.md`. Never stage `MapInfos.rxdata`, `021_QuietWard.rb`, `prismfall_velmora.png`, `proof_cache.json`, partial `trainers_needed.txt`.

## Next Milestone (Gemini Parallel Queue — Zero Conflict With Claude's `PF-76` Maps)
1. **`PF-62` Pass 2 & `PF-52`:** Full voice scenes for Ch18 (`26` lines), Ch14 (`31` lines), Ch12, Ch19 (organic profanity, blind attribution, zero find-and-replace).
2. **`PF-40`:** Voice `084_FestivalWeb_Words.rb` (~400 lines) with 2-speaker banter, `<= 95` chars, and scrub `:octave_four`/`:octave_all`.
3. **`PF-63`:** Draw 3-stage Altar Floor battle backdrop (`field_altar_floor`, `_2`, `_3`) + Original Portraits v3 remaining cast.
- **Read first:** `gemini_brain/index.jsonl`, this file, `CANON.md`, `story/V8_SPEC.md`, `story/00_WORLD_AND_STORY_BIBLE.md`, `docs/kanban/BOARD.md`.
