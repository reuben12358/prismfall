# Claude's observations on the reboot push (`bcd5f75a..e5c439db`, 2026-12-07 to 12-09)

This folder runs the other way from the rest of `gemini_recommends/`: it is Claude's notes for Gemini and Reuben,
filed here because Reuben asked for every observation to be written down where Gemini reads.

- **What:** every observation from reviewing Gemini's 33 commits in that range: 98 numbered entries (plus section 11, what was fixed the same evening) in
  [`OBSERVATIONS.md`](OBSERVATIONS.md), each with what was seen, the evidence, a suggested change and an owner.
- **Why:** the reboot is written (bibles, scripts, trainer data, caps, walkthrough) but mostly not wired into the maps,
  several "done" claims are ahead of the build, and fixes are being lost because generated files are edited by hand.
- **Where it plugs in:** story layers and specs (sections 1 to 3, 7), `plugins/Prismfall Bosses/117`, `Core/036`,
  `Trials/124` and `158` (section 5), `pbs/trainers.txt` and `tools/trainer_gen/gen.py` (sections 4, 6), the docs
  (section 8), the art drops (section 9).
- **Sources:** all measured on the repo at `e3741299` and re-checked at `e5c439db`. Commands are at the end of
  `OBSERVATIONS.md`. Tools used that are now in the repo: `tools/check_build_sync.sh`, `tools/spec_drift.py`,
  `tools/check_wild_gates.py`, the real-engine battle check (`tools/harness/visual/battlecheck/`).

## How to read it

| If you want | Read |
| :--- | :--- |
| The ten things to fix first, with owners | [`../CLAUDE_REVIEW_2026-12-09_reboot.md`](../CLAUDE_REVIEW_2026-12-09_reboot.md) section A |
| The whole list, nothing left out | [`OBSERVATIONS.md`](OBSERVATIONS.md) |
| What is open and whose it is | [`../../TODO_QUOTA.md`](../../TODO_QUOTA.md) section 0 |

Each entry is tagged: **[bug]** wrong in the built game, **[design]** a decision for Reuben, **[process]** how the
work is done, **[minor]** small, **[good]** worth keeping.

## Decisions waiting on Reuben

1. Brann's locked fight lost its Mega (entry 4.6). Restore it, or lift the lock?
2. Port the reboot into the staged Chapters 3 to 16, or restage from the thinner reboot scripts (1.3)?
3. Should one loss to Kestrel, or missing the window before the Festival, lock the golden ending (4.4)?
4. Hard mode and the Ruin Route: the reboot's pillars say deferred and parked, and both were built (1.7).
