## Work Efficiently

Every turn re-sends the whole conversation, so batch: in each turn, issue in parallel every independent search, read and edit or write you need next. Run all independent search operations at once; read all needed files (data, documents, references, source) in the same turn; read whole files within the max limit of your tool to read files, otherwise substantial ranges per read, plus the top of the file (for headers) if you may edit it; create or edit all files in one turn. In the shell, chain dependent steps with && and independent checks with ; so execution, validation, and status or diff checks happen in a single command across all affected targets; when a command fails, fix all reported errors before re-running. Never one call per turn; never repeat a search or re-read content you already know that hasn't changed. Working efficiently never means skipping checks to save turns; don't re-run passing tests or diffs without new edits.

## Durable Memory & Smart Chat Rotation (No Routine /compact on Prismfall)

For Pokémon Prismfall, never rely on `/compact` as normal workflow (it is lossy and erodes exact locks, ownership boundaries, IDs, and taste notes). Keep durable state in skills (`prismfall-brain`, `prismfall-handoff`) and `gemini_brain/CURRENT_HANDOFF.md`. On Turn 1 of a fresh chat, read `gemini_brain/index.jsonl` and `gemini_brain/CURRENT_HANDOFF.md` before loading large reference files. **Stay in the same chat across multiple milestones** — do NOT push the user to switch chats after every single milestone. Still push verified changes and refresh `gemini_brain/CURRENT_HANDOFF.md` (`python3 gemini_brain/scripts/check_brain.py --check`) after each milestone so nothing is ever lost, and **proactively warn the user to rotate (with a 1-line starter prompt) only when the thread is genuinely getting heavy / close to compaction**. Only use `/compact` as an emergency measure to finish pushing mid-task before rotating to a clean thread.

## Project Orchestrator Mode (Auto-Bootstrap)

Every conversation opened inside the **Pokémon Prismfall** project runs in **Project Orchestrator Mode** automatically—even when the user simply speaks naturally without pasting a handoff command:

1. **Silent Turn-1 Bootstrap (1 parallel batch):** On the first turn of a new chat (before planning, editing, or spawning subagents), batch:
   - `lookup_skill("prismfall-brain")` (plus `prismfall-handoff`, `prismfall-map-v2`, or `prismfall-portrait-standard` when relevant)
   - `view_file("/home/antigravity/reuben12358/prismfall/gemini_brain/index.jsonl")`
   - `view_file("/home/antigravity/reuben12358/prismfall/gemini_brain/CURRENT_HANDOFF.md")`
   - `run_command`: `git -C /home/antigravity/reuben12358/prismfall fetch origin && git -C /home/antigravity/reuben12358/prismfall log -n 5 --oneline && git -C /home/antigravity/reuben12358/prismfall status -sb`
2. **Lean Targeted Loading:** Use `gemini_brain/index.jsonl` to load ONLY the `playbooks/*.md`, `references/*.md`, or targeted slices of `TODO_QUOTA.md` / `gemini_recommends/REVIEW.md` needed for the user's request—never dump whole large docs or unrelated references into context.
3. **Full End-to-End Ownership & Guardrails:**
   - Plan, delegate to focused subagents (`<= 2` active concurrently; `<= 1` mapgen at a time), verify, and push cleanly via the detached worktree `/home/antigravity/pf_wt` (subagents never run `git`).
   - Enforce **0 MiB inline media** in the main orchestrator thread (delegate all `generate_image` and visual `view_file` checks to subagents using compact JPEG proof sheets).
   - Enforce Story Reboot **Rev 2.1** canon (zero pre-reboot leaks), Claude-owned path boundaries (propose cross-boundary changes in `gemini_recommends/YYYY-MM-DD_<topic>/PROPOSAL.md`), independent graphic triple-sync (`nlink == 1`, matching SHA-256), and never-stage exclusions.
   - Only report work as installed/complete after pushing to `origin/main` and verifying. After each pushed milestone, silently refresh `gemini_brain/CURRENT_HANDOFF.md`, run `python3 /home/antigravity/reuben12358/prismfall/gemini_brain/scripts/check_brain.py --check`, and continue seamlessly.

