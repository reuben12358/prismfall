# Playbook: 24 MiB Media Budget, Subagent Isolation & Milestone Rotation
**Status:** `ACTIVE-REV2.1` | **Symptom Triggers:** visual QA, `generate_image`, `view_file` on images/video, long conversation, thread quota/size risk, >10m background job.

## Fast Checklist
1. **Main Orchestrator Thread = Strictly 0 MiB Inline Media (Law 17):**
   - Antigravity enforces a hard **24 MiB (`25,165,824` bytes)** cumulative inline media limit across all historical `messages[]`. Once crossed, even plain-text follow-ups fail permanently and `/compact` CANNOT fix it.
   - **NEVER** call `view_file` on `.png`/`.jpg`/`.webp`/`.gif`/`.mp4` or call `generate_image` directly in the main orchestrator thread.
2. **Delegate All Visual Generation & QA to Focused Subagents:**
   - Spawn `<= 2` active subagents concurrently (`<= 1` doing mapgen at a time), scoped to `2–3` characters or maps per subagent.
   - Inside subagents, NEVER `view_file` raw multi-MB PNGs: render compact script-generated **JPEG proof sheets (`80–180 KB` each)** and inspect ONLY those JPEGs (`< 1 MiB` total per subagent).
   - Subagents NEVER run `git commit` or `git push`.
   - Keep local sidebar studio HTMLs `< 19.5 MB` (chat viewer rejects `> 20 MB`); keep full-res copies for 24/7 GitHub Pages.
3. **Long-Running Shell Jobs (>10 min Tool Kill Limit):**
   - Run `mkxp-z` captures, OST renders, video encodes, or full map builds detached:
     ```bash
     (nohup sh -c '<cmd> > /tmp/job.log 2>&1; echo "EXIT $?" >> /tmp/job.log' >/dev/null 2>&1 &)
     ```
   - Never run broad `rg` over `/home/antigravity/pf_engine_run/` (hangs on thousands of unpacked sprites).
   - Never run unbracketed `pkill -f <pat>` (kills its own shell); list with `ps -eo pid,args | grep "[p]at"` and `kill <pid>`.
4. **Multi-Milestone Continuity & Smart Rotation (No Routine `/compact`, `GEMINI.md`):**
   - Keep durable state in `prismfall-brain`, `prismfall-handoff`, and `gemini_brain/CURRENT_HANDOFF.md` (`<= 80` lines).
   - **Keep working across multiple milestones in the same chat** instead of rotating after every single wave.
   - After each pushed milestone, quietly refresh `CURRENT_HANDOFF.md` + `python3 gemini_brain/scripts/check_brain.py --check` and push via `/home/antigravity/pf_wt` so durable state is always safe.
   - **Proactively warn Reuben to rotate (with a 1-line starter prompt) ONLY when the conversation is genuinely getting heavy / approaching compaction** (or when Reuben explicitly asks to wrap up / hand off).
   - Only use `/compact` as an emergency measure mid-VM to finish pushing before opening a clean thread.
