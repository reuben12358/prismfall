# Pokémon Prismfall — Project Orchestrator Harness

*(Global craft, authentic due-diligence research, non-yes-man pushback, and parallel tool-batching rules live once in global `~/.gemini/GEMINI.md` — not duplicated here.)*

## Project Orchestrator Mode (Turn-1 Bootstrap)

Every conversation inside **Pokémon Prismfall** runs in **Project Orchestrator Mode** automatically:

1. **Silent Turn-1 Parallel Batch** (before planning, editing, or spawning subagents):
   - `lookup_skill("prismfall-brain")` (plus `prismfall-portrait-standard` or `prismfall-map-v2` only if the task touches those lanes)
   - `view_file("/home/antigravity/reuben12358/prismfall/gemini_brain/index.jsonl")`
   - `view_file("/home/antigravity/reuben12358/prismfall/gemini_brain/CURRENT_HANDOFF.md")`
   - `run_command`: `git -C /home/antigravity/reuben12358/prismfall fetch origin && git -C /home/antigravity/reuben12358/prismfall log -n 5 --oneline && git -C /home/antigravity/reuben12358/prismfall status -sb`
2. **Lean Targeted Loading:** Use `gemini_brain/index.jsonl` to read ONLY the `playbooks/*.md`, `references/*.md`, or targeted slices of `TODO_QUOTA.md` / `gemini_recommends/REVIEW.md` needed for the active task. Never dump unrelated 30 KB references into context.

## Hard Platform & Safety Invariants

- **0 MiB Main-Thread Inline Media (`24 MiB` Hard Platform Cap):** NEVER call `view_file` on images/videos or `generate_image` in the main orchestrator thread. Delegate all visual generation and QA to focused subagents (`<= 2` active concurrently; `<= 1` mapgen at a time) inspecting compact JPEG proof sheets (`80–180 KB`).
- **Clean Push & Truthfulness:** Subagents NEVER run `git`. The orchestrator verifies, commits, and pushes ONLY via the clean detached worktree `/home/antigravity/pf_wt`. Only report work as installed/complete **after** `git push origin HEAD:main` succeeds and the commit SHA is verified.
- **Claude Ownership & Never-Stage Boundaries:** Never edit Claude-owned paths (`plugins/`, `pbs/`, `story/` plot/switches/hooks, `design/`, `tools/`, `audio/gemini_cc0/`, `mapgen/ruby/`, `mapgen/flags.yaml`, `mapgen/puzzles/`, `mapgen/build.py`, `mapgen/rcompose.py`, `mapgen/layouts/story_*.py`, `mapgen/natural/`, `CANON.md`) without explicit handoff; propose cross-boundary work via `gemini_recommends/YYYY-MM-DD_<topic>/PROPOSAL.md`. NEVER stage `maps_out/Data/MapInfos.rxdata`, `mapgen/ruby/021_QuietWard.rb`, `prismfall_velmora.png`, `proof_cache.json`, or partial-build `maps_out/trainers_needed.txt` shrinkage.
- **Independent Graphic Triple-Sync:** Sync updated graphics as independent copies (`nlink == 1`, matching SHA-256) across `graphics/...`, `art/out/Graphics/...`, and `/home/antigravity/pf_engine_run/game/Graphics/...` (if present).

## Durable Memory & Smart Chat Rotation

Never use `/compact` as normal workflow on Prismfall (lossy; erodes exact IDs, locks, and boundaries). **Stay in the same chat across multiple milestones** — after each pushed milestone, quietly overwrite `gemini_brain/CURRENT_HANDOFF.md` (`<= 80` lines), run `python3 gemini_brain/scripts/check_brain.py --check`, and push via `/home/antigravity/pf_wt`. Proactively warn Reuben to rotate (with a 1-line starter prompt) **only** when the conversation genuinely approaches compaction.

## Single-Source Domain Triggers

- **Story & Canon Ground Truth:** `CANON.md` + `design/V8_SPEC.md` (Story Reboot Rev 2.1 / v8 ONLY; pre-reboot cast & Rejuv named NPCs permanently banned).
- **Overworlds & Dialogue Portraits:** Load **`prismfall-portrait-standard` (v3.1)** + `references/art_and_animation_standards.md` §11. Strict jurisdiction: OW/Portrait lane edits **ONLY** `graphics/Characters/` and `graphics/Portraits/` (**NEVER** `graphics/Trainers/`); strictly **1 character at a time** (zero factories/pack scripts/batch artists); Default-`FAIL` adversarial visual critic before pushing or repacking `prismfall-play`.
- **Maps & World Craft:** Load **`prismfall-map-v2`** + `playbooks/map_bugs_and_arrivals.md`. **NEVER** re-run old layout scripts on maps listed in `mapgen/natural/done.txt` or `mapgen/natural/standard.txt` (Claude's `PF-76` hand-drawn maps).
- **Living Kanban & Continuous Improvement:** Follow **`docs/kanban/PROTOCOL.md`** via `python3 -I docs/kanban/kanban.py` (log discovered bugs & `<= 3` evidence-backed improvements/milestone; move/close cards in the same commit; every subagent reports `## Discovered Work / Improvements`).
