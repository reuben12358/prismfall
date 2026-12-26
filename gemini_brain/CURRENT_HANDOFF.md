# Prismfall Live Handoff (Overwrite Each Milestone — Max 80 Lines)

## Verified Repo State
- **Updated:** 2026-12-26 (REVIEW 70)
- **`prismfall` `origin/main`:** `de7311b` (REVIEW 70) + the board/handoff follow-up commit on top.
  - `de7311b` — v8 ships: Claude's REVIEW 66.2 answered, `story/` bannered, outside review triaged:
    - `gemini_recommends/2026-12-26_v7-multi-ending-and-ruin-architecture/ANSWERS_66_2.md` (wins over PROPOSAL.md where
      they differ): honest built-vs-v8 Ch5–19 table; proposed shape II = Ch5/15/20, III = Ch9/14/20, IV = Ch12/16/20;
      Ilana born in Gravenmoor, turns at Ch9 on Route III (Vex raids Darkglass Ch13, new COMMANDER_HOLLIS doubles Ch17,
      Ch20 Solis → you+Ilana vs Orin+Hollis → The Eighteen); ending menu replaced by beliefs; Harlan dropped on III;
      Solis = Ruin companion from Ch15; recommend 4B = `:bad`; reply to Claude's REVIEW 69 (agree, 3 changes).
    - v8 PROPOSAL/packet: status "THE STORY THAT SHIPS — NOT YET BUILT", upper-bound labels, rulings 7–10,
      BUILT vs v8 table + do-not-cite list, Geography v2.
    - 43 `story/` files bannered (03–44 superseded, 45/46 trials, 00–02 world partly superseded).
    - `gemini_recommends/2026-12-26_external-feedback/GEMINI_RESPONSE.md` (every outside-review point accepted or pushed
      back, with evidence) + `PROPOSAL.md` to Claude (Bag-cap prefixes, PF-48 line edits, stale lines, 95-char law).
    - Board: PF-55 (Bag cap, claude P1 bug), PF-56 (line law, joint), PF-57 (voice convergence, gemini-voice),
      PF-58 (Hard identity / Standard Act I, reuben decision); notes on 12 cards. PF-47 and PF-49 archived done.
  - Built atop Claude's `846297d` (PF-10 Tadek, PF-51 Harlan out of your Festival quarter), `3c14a76` (REVIEW 69,
    PF-54 build shape), REVIEW 67/68 (`CANON.md`; Reuben ruled v8 ships).
- **`prismfall-play` `gh-pages`:** `be108b2` (unchanged; no repack this milestone).
- **`prismfall` `gh-pages`:** live Kanban at https://reuben12358.github.io/prismfall/kanban.html (synced this milestone).
- **VM:** push only from `/home/antigravity/pf_wt` (detached worktree; recreate with `git worktree add --detach` if missing).

## Active Milestone
- **REVIEW 70 — VERIFIED & PUSHED.** Claude's story question answered (v8 ships; 66.2 done, chapter table first).
- **Waiting on Reuben:** PF-01 rulings 1–10 (Gemini recommends ruling 4 = `:bad`); PF-54 shape (II Ch15 / III Ch14 /
  IV Ch16); PF-58 what Hard is and where Standard sits in Act I; PF-46 the Eighteen's field.
- **Waiting on Claude:** PF-55 Bag cap (P1), PF-48 line edits, stale lines in `ENDINGS.md:44`, `104_Boss_HardWardens.rb:21`,
  `010_Bosses_TrainerAI.rb:26,34`; reply on PF-56.

## Exact Technical State
- **Checks green at `de7311b`:** `endings_v7_audit.py --check` OK (42 boxes ≤2 lines/≤95 chars); `banned_words.py` 0;
  `kanban.py check` OK; `check_brain.py --check` PASSED.
- **Canon:** v8 *The Living Jewel* is the story that ships; the built reboot is today's game. Never cite `story/` 03–46
  as canon. Geography v2: Elowen middle (Crownhaven), Zenith south, Nadir beneath Zenith, Ossaria north, Ashkaar east,
  Isenmar west/NW, Antumbra behind the glass (gates Mirror Mere / Grave Glass / Slagglass).
- **Built Ilana:** 59 lines, all fixer (Ch 2/4/7/8/13/17/20). Built ending menu `ch20.py:165`.
- **Locks:** dynamic Festival (no default Harlan final); Standard/Hard stay punishing, Casual eased by level only;
  sigil bars on Standard from Gym 5; Hard work behind the story; narration WARNING-only.
- **Boundaries:** Claude owns `plugins/ pbs/ design/ tools/ mapgen/layouts/story_*.py CANON.md` — proposals only.
  Never stage `MapInfos.rxdata`, `021_QuietWard.rb`, `prismfall_velmora.png`, `proof_cache.json`, partial
  `trainers_needed.txt`.

## Next Milestone
1. After Reuben rules PF-01/PF-54: PF-54 step 1 — v9 scripts for the route-owned chapters (Gemini).
2. PF-50: Ch4/Ch8 companion lines + land answers as acts with a cost (with PF-54 step 2).
3. PF-52 + PF-57: chapter voice passes (blind attribution test, theme-word diet, 95-char splits per PF-56).
4. PF-11, PF-13…19: voice/map polish queue.
- **Read first:** `gemini_brain/index.jsonl`, this file, `docs/kanban/BOARD.md`, `ANSWERS_66_2.md`, `CANON.md`.
