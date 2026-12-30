# Playbook: Git Push, Clean Worktree & Graphic Triple-Sync
**Status:** `ACTIVE-REV2.1` | **Symptom Triggers:** pushing to `origin/main`, syncing graphics, dirty working tree, hardlink drift, Claude-owned file collision.

## Fast Checklist
1. **Subagent Git Ban:** Subagents NEVER run `git commit` or `git push`. Only the parent orchestrator verifies, commits, and pushes.
2. **Ownership Gate (Check BEFORE editing or staging):**
   - **Claude-owned (NEVER edit without explicit handoff / `PROPOSAL.md`):** `plugins/`, `pbs/`, `story/` (plot/switches/hooks), `design/`, `tools/`, `audio/gemini_cc0/`, `mapgen/ruby/`, `mapgen/flags.yaml`, `mapgen/puzzles/`, `mapgen/build.py`, `mapgen/rcompose.py`, `mapgen/layouts/story_*.py`, `mapgen/natural/`, `CANON.md`.
   - **Gemini-owned:** `graphics/`, `art/out/Graphics/`, `gemini_brain/`, `gemini_recommends/`, `GEMINI.md`, non-story `mapgen/layouts/*.py` (excluding maps in `mapgen/natural/done.txt` or `standard.txt`), `mapgen/specs/*.yaml`, `mapgen/data/raw/*.npy`, rebuilt `maps_out/Data/Map[0-9]*.rxdata`, spoken dialogue voice elevation.
3. **Graphic Triple-Sync Gate (independent copies — NO hardlinks!):**
   - Copy every updated graphic into:
     1. `graphics/...`
     2. `art/out/Graphics/...`
     3. `/home/antigravity/pf_engine_run/game/Graphics/...` (if present)
   - Verify `nlink == 1` AND identical SHA-256 across all copies:
     ```bash
     stat -c '%h %n' <f1> <f2> <f3> && sha256sum <f1> <f2> <f3>
     ```
4. **Push ONLY via clean detached worktree `/home/antigravity/pf_wt`:**
   ```bash
   git -C /home/antigravity/reuben12358/prismfall fetch origin
   # If /home/antigravity/pf_wt does not exist:
   git -C /home/antigravity/reuben12358/prismfall worktree add --detach /home/antigravity/pf_wt origin/main
   # Otherwise reset cleanly:
   git -C /home/antigravity/pf_wt fetch origin && git -C /home/antigravity/pf_wt checkout --detach origin/main
   ```
   - Copy ONLY verified target files into `/home/antigravity/pf_wt`.
   - Verify ZERO forbidden files are staged:
     - `maps_out/Data/MapInfos.rxdata`
     - `mapgen/ruby/021_QuietWard.rb`
     - `prismfall_velmora.png`
     - `proof_cache.json`
     - partial-build `maps_out/trainers_needed.txt` shrinkage
   - Inspect `git -C /home/antigravity/pf_wt diff --cached --stat`, commit, and push:
     ```bash
     git -C /home/antigravity/pf_wt commit -m "<clear message>" && \
     git -C /home/antigravity/pf_wt push origin HEAD:main
     ```
5. **Post-Push Truthfulness:**
   - NEVER claim assets or fixes are "installed" until `git push origin HEAD:main` succeeds and the commit SHA is verified.
   - If `gemini_brain/` changed, run `python3 gemini_brain/scripts/check_brain.py --check`.
