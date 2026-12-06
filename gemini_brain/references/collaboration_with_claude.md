# Claude Collaboration, File Ownership & Git Hygiene

Prismfall is co-built by **Gemini** (art, animation, portraits, battlebacks, UI reskins, world/map craft, review studios, audio auditions/mastering, proposals) and **Claude** (Ruby plugins, PBS data, story scripts, story layers, puzzle proofs, real-engine continuous walkthroughs, packaging).

---

## 1. Strict Path Ownership Boundaries

| Owner | Paths (NEVER cross without explicit coordination) |
| :--- | :--- |
| **Claude-Owned (Gemini: READ-ONLY!)** | `plugins/`, `pbs/`, `story/`, `design/`, `tools/`, `audio/gemini_cc0/`, `mapgen/ruby/`, `mapgen/flags.yaml`, `mapgen/puzzles/`, `mapgen/layouts/story_*.py` |
| **Gemini-Owned (Primary Craft Lane)** | `graphics/` & `art/out/Graphics/` (synced), `mapgen/layouts/<town/gym/batch6*>.py`, `mapgen/specs/*.yaml` (only for Gemini-owned maps — re-run Claude's `story_*.py` after!), `mapgen/data/raw/*.npy`, `maps_out/Data/Map*.rxdata` (for rebuilt maps), `gemini_recommends/YYYY-MM-DD_<topic>/` |
| **Shared Handoff Docs (Read before starting!)** | `TODO_QUOTA.md` (only do items marked `(Gemini)`), `gemini_recommends/REVIEW.md`, `mapgen/REFINE_QUEUE.md`, `art/HANDOFF_GEMINI.md` |

---

## 2. Proposal & Handoff Protocol
- To request ANY change in Claude-owned code/data (flag registration, portrait `CAST` registration, trainer type, cutscene hook, CG player, bug fix), create:
  `gemini_recommends/YYYY-MM-DD_<short-topic>/PROPOSAL.md`
  Include exact file paths, line numbers, verified reproduction/checks, and what is already pushed vs requested.
- Claude answers in `gemini_recommends/REVIEW.md` (`ADOPT` / `ADAPT` / `REJECT` / `ASK`), logs map work in `mapgen/REFINE_QUEUE.md`, and tracks open work in `TODO_QUOTA.md`.
- **Golden honesty rule (2026-11-21):** **Only claim art or fixes that are actually pushed to `origin/main`.** Claude verifies commits directly against `github/main`.

---

## 3. Git Push & Triple-Sync Protocol
- **Main working tree (`/home/antigravity/reuben12358/prismfall`) is often messy** (dirty scratch, untracked builds). **NEVER commit/push directly from a messy tree.**
- **Always push from the clean detached worktree `/home/antigravity/pf_wt`:**
  1. `git -C /home/antigravity/pf_wt fetch origin`
  2. `git -C /home/antigravity/pf_wt checkout --detach origin/main` (verify `status -sb` clean)
  3. Copy ONLY the verified target files into `/home/antigravity/pf_wt` (and sync independent copies to `/home/antigravity/pf_engine_run/game/`).
  4. Verify `stat -c '%h' <file>` is `1` (`nlink == 1`, independent copy, no hardlinks!) and `sha256sum` matches across `graphics/`, `art/out/Graphics/`, and `pf_engine_run/game/Graphics/`.
  5. Verify `git -C /home/antigravity/pf_wt diff --stat` has ZERO unintended files.
  6. Commit with clear message and push: `git -C /home/antigravity/pf_wt push origin HEAD:main`.
- **NEVER stage or commit:**
  - `maps_out/Data/MapInfos.rxdata`
  - `mapgen/ruby/021_QuietWard.rb` (Claude-owned)
  - `maps_out/trainers_needed.txt` shrinkage caused by partial map builds (`git checkout -- maps_out/trainers_needed.txt` before committing!)
  - `prismfall_velmora.png`
- **ALWAYS commit alongside map edits:**
  - `mapgen/data/raw/NNN.npy` (forgetting `.npy` files breaks `build.py` for everyone!)
  - Updated `mapgen/specs/NNN_*.yaml` and rebuilt `maps_out/Data/MapNNN.rxdata` (plus copy `MapNNN.rxdata` to `/home/antigravity/pf_engine_run/game/Data/`).
- **Subagent Git Rule:** Subagents NEVER run `git commit` or `git push`. The parent orchestrator audits, syncs, and pushes.
