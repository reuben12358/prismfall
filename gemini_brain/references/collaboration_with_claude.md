# Claude Collaboration, File Ownership & Git Hygiene
**Status:** `ACTIVE-REV2.1` | **Playbook:** `playbooks/git_push_triple_sync.md`

Prismfall is co-built by **Gemini** (art, animation, portraits, battlebacks, UI reskins, world/map craft, review studios, audio auditions/mastering, proposals) and **Claude** (Ruby plugins, PBS data, story scripts, story layers, puzzle proofs, real-engine continuous walkthroughs, packaging).

---

## 1. Strict Path Ownership Boundaries

| Owner | Paths (NEVER cross without explicit coordination) |
| :--- | :--- |
| **Claude-Owned (Lead Systems & Continuity Engineer)** | `plugins/`, `pbs/`, `design/SPINE.md`, `design/NARRATIVE_KEYS.md`, `design/FLAGS.md`, `tools/`, `audio/gemini_cc0/`, `mapgen/ruby/`, `mapgen/flags.yaml`, `mapgen/puzzles/`, `mapgen/build.py`, `mapgen/rcompose.py`, `mapgen/layouts/story_*.py` *(plus `story/*.md` plot outcomes, switches, choice keys, and battle/staging hooks)* |
| **Gemini-Owned (Creative, Visual, Audio & Dialogue Director)** | `graphics/` & `art/out/Graphics/` (all art, B2W2 anims, portraits, battlebacks, CGs, VFX, UI, Studios Ch1–5), `mapgen/layouts/<towns/gyms/routes/interiors>.py`, `mapgen/specs/*.yaml` (non-story geometry & optional interiors/cameos), `mapgen/data/raw/*.npy`, `maps_out/Data/Map*.rxdata` (for rebuilt maps), `gemini_recommends/`, **Spoken Dialogue Elevation (`story/*.md` character voice, humor, impact & humanity), Town NPC/Codex flavor, Sound Direction & Mastering** *(Reuben-approved Charter, 2026-12-07)* |
| **Dialogue Ownership Zero-Collision Protocol (2026-12-07)** | Gemini owns elevating spoken dialogue & flavor across Prismfall (`story/*.md` + map NPCs/Codex). **Hard safety contract with Claude:** NEVER alter plot outcomes, switch/variable IDs (`S1xx`/`V1xx`), choice keys, trainer IDs, battle triggers, item grants, or stage coordinates. **Wave 1 (NOW):** Elevate `story/36_SCRIPT_CH17.md` → `story/42_SCRIPT_RUIN_KING.md` (Ch17–Ch21, Post-Game, Ruin) *before* Claude stages `story_ch17..21.py`. **Wave 2 (NEXT):** Elevate Ch0–Ch16 with clean per-chapter `old → new` diffs so already-walked `story_ch0..16.py` layers sync cleanly without breaking walks. |
| **Cutscene & Game Over Direction (Joint)** | Gemini leads visual choreography, acting sheets, VFX overlays, pacing & CG framing; Claude owns `017_AdvancedAnimations.rb` / `031_GameOvers.rb` runtime hooks & safety. |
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
