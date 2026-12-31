# Playbook: Milestone Checkpointing & Smart Chat Rotation
**Status:** `ACTIVE-REV2.1` | **Symptom Triggers:** wrapping up a milestone, checkpointing `CURRENT_HANDOFF.md`, syncing brain drift, pre-compaction rotation, resuming Prismfall in a fresh chat.

Never rely on `/compact` as normal workflow on Pokémon Prismfall (compaction is lossy and erodes exact ownership paths, `S1xx`/`V1xx` IDs, sprite dimensions, sync states, and subtle review feedback). Keep durable state updated after every pushed milestone, **work continuously across multiple milestones in the same chat**, and **warn Reuben to rotate ONLY when the thread genuinely approaches compaction**.

---

## Mode A — Fresh-Chat Bootstrap (Turn 1)

*(Also triggered automatically by repo root `GEMINI.md` Project Orchestrator Mode.)*

1. Issue **one parallel batch** on Turn 1:
   - `lookup_skill("prismfall-brain")` (plus `prismfall-portrait-standard` or `prismfall-map-v2` only when relevant)
   - `view_file("/home/antigravity/reuben12358/prismfall/gemini_brain/index.jsonl")`
   - `view_file("/home/antigravity/reuben12358/prismfall/gemini_brain/CURRENT_HANDOFF.md")`
   - `run_command`: `git -C /home/antigravity/reuben12358/prismfall fetch origin && git -C /home/antigravity/reuben12358/prismfall log -n 5 --oneline && git -C /home/antigravity/reuben12358/prismfall status -sb`
2. Use `index.jsonl` to pick ONLY the relevant `playbooks/*.md`, `references/*.md`, `CANON.md` / `design/V8_SPEC.md`, or targeted slices of `TODO_QUOTA.md` / `gemini_recommends/REVIEW.md` / `docs/kanban/BOARD.md` needed for the active milestone.

---

## Mode B — Quiet Milestone Checkpoint (Stay in Chat)

After every pushed milestone, do **NOT** push Reuben to switch chats right away:

1. Verify work is pushed to `origin/main` via `/home/antigravity/pf_wt` (graphics triple-synced `nlink == 1`, SHA-256 identical; zero forbidden files staged; Kanban cards moved/closed in the same commit).
2. Promote any new permanent rules/locks to `gemini_brain/`, sync to the installed skill via:
   ```bash
   python3 /home/antigravity/reuben12358/prismfall/gemini_brain/scripts/check_brain.py --pull-to-skill
   ```
   *(Automatically removes any stale orphan `CURRENT_HANDOFF.md` from the static skill directory.)*
   Persist with `update_skill(name="prismfall-brain", skill_dir="/home/antigravity/.gemini/skills/prismfall-brain")`.
3. Overwrite `gemini_brain/CURRENT_HANDOFF.md` (`<= 80` lines, with the four required sections: `## Verified Repo State`, `## Active Milestone`, `## Exact Technical State`, `## Next Milestone`).
4. Run `python3 /home/antigravity/reuben12358/prismfall/gemini_brain/scripts/check_brain.py --check` (also runs `docs/kanban/kanban.py check`) and push `gemini_brain/` via `/home/antigravity/pf_wt`.
5. **Continue straight into the next milestone in this same chat.**

---

## Mode C — Pre-Compaction Rotation Warning

Only prompt Reuben to rotate to a fresh chat when:
- The conversation is genuinely approaching compaction (multiple heavy milestones / long tool history), **OR**
- Reuben explicitly asks to wrap up / hand off / rotate.

Complete the Quiet Checkpoint above first, tell him clearly *"we're getting close to compaction — good moment to switch to a fresh chat whenever you're ready"*, and give a 1-line starter prompt:
```text
Resume Prismfall via prismfall-brain and gemini_brain/CURRENT_HANDOFF.md — next milestone: <short milestone title>
```

## Emergency `/compact` Rule
Only use `/compact` if a single unfinished task got huge mid-VM and you just need to finish verifying and pushing to `origin/main` before opening a fresh chat. Immediately checkpoint and rotate afterward.
