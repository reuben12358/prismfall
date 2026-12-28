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
- **Main Cast Original Portraits v3 — 6 / 12 New Cast `CLEAN_PASS` (`7 / 14` Total Incl. Locked `JUNO`):**
  - Reuben approved **`REID v3`** ("yep reid is fine now — start working on the rest of the main cast, base portraits first, no expressions needed yet").
  - Completed **6-for-6 indisputable 10/10 `CLEAN_PASS`** solo portraits under `/tmp/portraits_v3/<id>/<ID>.png` (100% native 1:1 grid extraction, `23–26` curated colors, `DR=255`, `brightEdge=0` on Warm Cream HGSS `#f6f0e0` & Dark boxes, zero Desolation reskins, zero same-face): **`REID`**, **`TESSA`**, **`MILA`**, **`ROMAN`**, **`MINA`**, **`ORIN`** — all 6 published live in `overworld-redos.html` inline beside `SHIV · NOVA · GARRET · JUNO` (staged for Reuben's review before replacing `graphics/Portraits/`).
  - **Paused cleanly on remaining 7 Main Cast** (`ILANA`, `VEX`, `SOLIS`, `HARLAN`, `ASTRID`, `MAREN`, `DARO`) because `gemini-nano-banana-3` (`generate_image`) hit its ~3-hour quota cooldown right after `ORIN v3` finished — zero corner-cutting during cooldown; resume strictly 1-by-1 once reset!
- **Claude's immediate solo queue (`PF-50`, `PF-64`–`PF-67`, `PF-73`/`PF-74`):** Step-3 Scriptbook §A–§E, `STORY_ACE_BREAKS`, Ch19 narration strips, credits roll + Electivire tutor, map fixes.
- **Reuben's lane:** Review 6 Main Cast Original Portraits v3 (`REID, TESSA, MILA, ROMAN, MINA, ORIN`) in `overworld-redos.html` + confirm whether installing approved v3 base portraits should remove stale legacy `SHIV`-clone `ID_<expr>.png` files so `014_Portraits.rb` cleanly falls back to new `ID.png` across all scenes.

## Exact Technical State
- **Permanent 2026-12-27 Art Locks (`GEMINI.md`, `prismfall-brain`, `prismfall-portrait-standard` v3):**
  1. **Strict Jurisdiction:** OW/Portrait lane edits ONLY `graphics/Characters/` and `graphics/Portraits/` — NEVER touches `graphics/Trainers/` or displays 2D Battle Fronts.
  2. **Strictly 1 Character at a Time (Zero Factories):** Permanently ban multi-character pack scripts (`build_pack_*.py`, `craft_tweak*.py`), shared doll/walk helpers, and batch artist subagents.
  3. **Original Prismfall Portraits v3:** Study Desolation (`SHIV/NOVA/GARRET`) + `JUNO` art level (`~75%–96%` tight close-up, `#000000`/ink-dark lashes & occlusion + selective colored outlines, `22–32` colors, anti-trace full-body F0 + OW D0 + RGB swatch sheet, exact `1:1` `55×55`–`64×64` native-grid crop, ZERO blind Python face-repainting or median-blur downsampling) applied to 100% original Prismfall characters, vetted on 0.2s visual appeal on HGSS Warm Cream `#f6f0e0` & Dark boxes.
- **Locked Canon & Boundaries:** `CANON.md` + `story/00_WORLD_AND_STORY_BIBLE.md`; `<= 95` rendered chars / `<= 2` lines; `WARNING:`-only narration; push ONLY via `/home/antigravity/pf_wt`; Claude owns `plugins/ pbs/ design/ tools/ mapgen/layouts/story_*.py CANON.md`; never stage `MapInfos.rxdata`, `021_QuietWard.rb`, `prismfall_velmora.png`, `proof_cache.json`, partial `trainers_needed.txt`.

## Next Milestone (Gemini Parallel Queue)
1. **Main Cast Original Portraits v3 (Remaining 7 / 12 — Resume after ~3h `generate_image` reset):** `ILANA`, `VEX`, `SOLIS`, `HARLAN`, `ASTRID`, `MAREN`, `DARO` strictly 1 character per solo artist + ruthless Art Director sign-off, then install all Reuben-approved Main Cast base portraits into `prismfall` + `prismfall-play`!
2. **Next Portrait Waves (after Main Cast approved):** Gym Leaders & Key Cast (`CALISTA`, `TOVE`, `LARCH`, `HOLLIS`, `AURELIUS`, `DORIAN`, `TAMSIN`, etc.) strictly 1-by-1.
3. **Any Individual OW Refinements:** Only 1 character at a time upon Reuben's feedback in `overworld-redos.html`.
- **Read first:** `gemini_brain/index.jsonl`, this file, `CANON.md`, `story/00_WORLD_AND_STORY_BIBLE.md`, `docs/kanban/BOARD.md`.
