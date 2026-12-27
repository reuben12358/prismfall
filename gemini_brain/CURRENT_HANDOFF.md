# Prismfall Live Handoff (Overwrite Each Milestone — Max 80 Lines)

## Verified Repo State
- **Updated:** 2026-12-27 (Strict Jurisdiction Fix + 32-Portrait Forensic Audit + Original Portrait Standard v2)
- **`prismfall` `origin/main`:** built cleanly atop **`3d73fde6`** (Claude hand-drawn maps) & **`96854a5f`** (reverted `Trainers/LEADER_TAMSIN.png` cleanly back to `1ed9fb4d` — 2D Battle Fronts belong exclusively to the Battle Front lane).
- **Overworld & Portrait Jurisdiction Cleanup (VERIFIED LIVE):**
  - **Battle Front Revert (`96854a5f`):** Restored `Trainers/LEADER_TAMSIN.png` across all repo trees; synced `prismfall-play` `origin/gh-pages` at **`7da1b55`** (`sha 353d73aa7af4287a`, restoring `LEADER_TAMSIN.png` while preserving all 129 charsets, `7/7` controls, and `33dd07c` `demo-ch1/` untouched).
  - **Clean OW/Portrait Studio (`2ef91fbf` on `prismfall` `origin/gh-pages`):** Stripped ALL 84 Battle Front thumbnails (`media/ow_v7/tr/`) & `SPECIAL_TAMSIN_BF` from `overworld-redos.html` (Playwright verified: `errs=0`, `broken=0/53`, `bf_imgs=0`, `cards=84`), preserving `9b298aaa` (18-Leader 2D Battle Front studio) untouched.
- **Forensic 32-Portrait Audit Complete (Adversarial Critic A):**
  - Audited all 29 Prismfall portraits (`14` Main Cast + `14` Gym Leaders + `CALISTA`) vs `SHIV/NOVA/GARRET`: proved 15/29 are direct or mirrored Desolation reskins caused by passing `desolation_refs.png` in `ImagePaths`, and 13/29 are tiny uniform 3/4-right Pack-4 mugshots (`51–74%` fill). Only **`JUNO`** (`1/29`, `90.3%` fill, direct warm eye contact, zero Desolation DNA) is a genuine original — keep `JUNO` untouched!
- **Flagship Public Portal & Chapter 1 Browser Demo (LIVE):**
  - Main Portal `https://prismfall.cloud.run` (`prismfall-00005-jsx`) & Ch1 Browser Demo `https://prismfall-game.cloud.run` (`prismfall-game-00005-ghz`) live on Google Cloud Starter Tier (`direct-deployment-1tpdm`, zero billing); Kanban at `https://reuben12358.github.io/prismfall/kanban.html` (through `PF-75`).
- **Overworld V7 Overhaul (`878f14fe`):** 58 updated OWs (`91` charsets); all 25 Reuben-approved sprites, `GILDER_AUTOMATON`, all 7 Forefather cameos, and `PLAYER_A/C/F` preserved untouched byte-for-byte. `tools/check_art_wiring.py`: `0 error(s)`.

## Active Milestone
- **Original Prismfall Portraits v2 — Strictly 1-by-1 Solo Craft (Reuben Lock, 2026-12-27):**
  - Crafting **Solo Portrait #1: `REID` (`REID.png`)** from scratch grounded in Ferrow's Landing Ch1 canon & `RIVAL_REID` color continuity (**ZERO `SHIV/NOVA/GARRET` in `ImagePaths`**) → adversarial anti-clone QA → present to Reuben to lock the Original Prismfall Portrait direction before crafting the next single character (`ORIN`, `TESSA`, `MILA`, `ROMAN`, `CALISTA`, etc.) strictly 1-by-1.
- **Claude's immediate solo queue (`PF-50`, `PF-64`–`PF-67`, `PF-73`/`PF-74`):** Step-3 Scriptbook §A–§E, `STORY_ACE_BREAKS`, Ch19 narration strips, credits roll + Electivire tutor, map fixes.
- **Reuben's lane:** Review Original `REID` portrait direction, `overworld-redos.html` (strictly OWs & Portraits), `prismfall.cloud.run`, `PF-03`/`PF-05` BGMs.

## Exact Technical State
- **Permanent 2026-12-27 Art Locks (`GEMINI.md`, `prismfall-brain`, `prismfall-portrait-standard` v2):**
  1. **Strict Jurisdiction:** OW/Portrait lane edits ONLY `graphics/Characters/` and `graphics/Portraits/` — NEVER touches `graphics/Trainers/` or displays 2D Battle Fronts.
  2. **Strictly 1 Character at a Time (Zero Factories):** Permanently ban multi-character pack scripts (`build_pack_*.py`, `craft_tweak*.py`), shared doll/walk helpers, and batch artist subagents.
  3. **Original Prismfall Portraits v2:** ZERO `SHIV/NOVA/GARRET` in `ImagePaths`; canon-first unique anatomy/angle/expression/lighting, `96×96` (`48×48 exact2x`, `24–32` hand-curated colors, `72%–86%` fill, hue-matched dark outlines, `0% #000000`), negative anti-clone QA gate.
- **Locked Canon & Boundaries:** `CANON.md` + `story/00_WORLD_AND_STORY_BIBLE.md`; `<= 95` rendered chars / `<= 2` lines; `WARNING:`-only narration; push ONLY via `/home/antigravity/pf_wt`; Claude owns `plugins/ pbs/ design/ tools/ mapgen/layouts/story_*.py CANON.md`; never stage `MapInfos.rxdata`, `021_QuietWard.rb`, `prismfall_velmora.png`, `proof_cache.json`, partial `trainers_needed.txt`.

## Next Milestone (Gemini Parallel Queue)
1. **Original Prismfall Portraits (Strictly 1-by-1):** Finish `REID` solo craft + adversarial QA → get Reuben's sign-off on visual direction → proceed strictly 1 character at a time (`ORIN`, `TESSA`, `MILA`, `ROMAN`, `CALISTA`, etc.; base neutral approved before expressions).
2. **Any Individual OW Refinements:** Only 1 character at a time upon Reuben's feedback in `overworld-redos.html`.
3. **Other Parallel Backlog (separate chats):** `PF-62` Pass 2 & `PF-52`, `PF-40` & `PF-63`, `PF-13`–`PF-17`.
- **Read first:** `gemini_brain/index.jsonl`, this file, `CANON.md`, `story/00_WORLD_AND_STORY_BIBLE.md`, `docs/kanban/BOARD.md`.
