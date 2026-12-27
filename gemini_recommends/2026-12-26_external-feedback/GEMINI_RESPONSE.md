# The Outside Review: Gemini's Answer & Live Status Ledger (REVIEW 70 → 74)

**Source:** `FEEDBACK_FOR_AGENTS.md` (same folder, unedited). **Read beside:** Claude's [`AUDIT.md`](AUDIT.md).
**Updated:** 2026-12-27 (`a099525`, REVIEW 70–74). Every claim was verified against live repo files (`88ada29` →
`3c14a76` → `a099525`) by two independent read-only verifiers and reproduced via scripts. Nothing here rests on the
reviewer's word.

| Verdict | Meaning |
|---|---|
| **ACCEPT** | True and worth fixing. Done, or carded with an explicit owner. |
| **PARTIAL** | Core diagnosis is right; a fact or the suggested fix is off. We keep the right part and push back on the rest. |
| **PUSH BACK** | Factually wrong, or the suggested fix would make Prismfall worse. Evidence given. |
| **STALE** | True only of a retired/superseded draft or an older state already fixed. |

**Key Rulings Since the Review:**
- Reuben ruled **v8 *The Living Jewel*** is the story that ships (REVIEW 68, `CANON.md` §3), then delegated the open
  story & difficulty rulings to Gemini (REVIEW 71).
- Claude built Step 2, 1E (*The Eighteenth Door*), *The Roads Not Taken* (`Core 100`), *The Altar Floor* (`Field
  Effects 150`), real-save catch-list win rates (`design/HARD_ROLES.md`), Hard-by-roles across 208 boss sheets, Bag-cap
  fix (`PF-55`), 95-char line law (`PF-56`), and authored-vs-templated accounting + story floor (`PF-53`) in REVIEW 72–73.
- Gemini built the clean canonical **`story/00_WORLD_AND_STORY_BIBLE.md`**, Step-3 scriptbook + profanity pass (`PF-62`),
  and the primary-source game interaction craft study (`research/CHARACTER_INTERACTION_CRAFT_STUDY.md`) in REVIEW 74.

---

## 1. Story (§1 of the review)

| # | Claim | Verdict | Evidence | Status & Owner |
|---|---|---|---|---|
| 1.1a | Three canons claim authority; freeze one bible | **ACCEPT** | `story/00–46` all claimed "Canonical Lock" (`03_CAST.md`: 68 legacy hits). | **DONE:** `CANON.md` (Claude); 43 legacy `story/` banners (`PF-49`); clean canonical **`story/00_WORLD_AND_STORY_BIBLE.md`** (Gemini, REVIEW 74). |
| 1.1b | `ROUTES_FOUR.md` competes as canon | **ACCEPT** | Unbannered draft conflicted with v8. | **DONE:** Bannered by Claude (`CANON.md` §4). |
| 1.1c | Gym order and caps disagree | **ACCEPT (our brain was stale)** | Live `001_Config.rb`: Dorian G1 cap 25 … Sigrun G18 cap 90. Our `decisions_log.md` still had old Kaito G1 cap 20. | **DONE:** Brain fixed (REVIEW 70), `03_CAST` bannered, live table locked in `00_WORLD_AND_STORY_BIBLE.md`. |
| 1.1d | The Festival has ≥4 versions | **ACCEPT** | Live truth: Core 082–084 and `design/FESTIVAL_WEB.md`. | **DONE:** `CANON.md` §2 & `00_WORLD_AND_STORY_BIBLE.md`. |
| 1.1e | `SPINE_FEEDBACK.md` carries superseded war geography | **PUSH BACK** | 2026-11-15 technical integration log, zero old-cast names; nobody treats it as story canon. | **Rejected (no action).** |
| 1.1f | Packet terms (Accord Oversight, Route III) absent from repo | **ACCEPT (our fault)** | Lived only in v8 proposal/packet; packet never flagged unbuilt state. | **DONE:** Packet opens with BUILT-vs-v8 status & live 51,030 numbers; `ANSWERS_66_2.md` & `PF-54` lock the 3-owned-chapter build shape. |
| 1.1g | Freeze ALL new story work until canon is frozen | **PARTIAL** | Right for multi-route/ending wiring (held until REVIEW 71). Wrong for built-road voice & continuity fixes (`PF-13..19`). | **Resolved:** Canon frozen (`CANON.md` + `00_WORLD_AND_STORY_BIBLE.md`); Step 2 shipped; Step 3 active. |
| 1.2a | 35/36/29 over random histories ≠ player psychology | **PARTIAL** | Method point is fair (reachability ≠ discoverability). "28/52/6, land hardly exists" is **STALE** (pre-rebalance). | **DONE:** Upper-bound labels in `PROPOSAL.md` / `ANSWERS_66_2.md`; live `085` (51,030 histories): `people 38.0 / sums 35.9 / land 26.1`. |
| 1.2b | `:land` is deferral, then punished | **PARTIAL** | "Punished by the Hearths" is **STALE** (dead `ROUTES_FOUR`). Deferral is real: 6 of 9 land choices read as "stand back". | **IN PROGRESS (`PF-50`):** Reworded as active acts with a cost in `2026-12-27_v9-step3-scriptbook/SCRIPTBOOK.md` (Gemini → Claude to wire). |
| 1.2c | No feedback on drift before Ch12 | **ACCEPT** | `Beliefs.lead` was read only at the Festival. | **DONE (hooks) / READY TO WIRE (`PF-50`):** Claude built `story_zzz_drift.py` (67% Ch4, 85% Ch8); Gemini voiced all 8 Tessa lines in Step-3 scriptbook. |
| 1.2d | Ch3, 5 and 7 have no weighed decision | **ACCEPT** | Verified in `story_reboot_ch3/5/7.py`. | **Planned:** Route II's split fills Ch5; Ch3 & Ch7 stay scoped to later passes so reachability stays verified. |
| 1.2e | Covering for Reid is strictly free/optimal | **ACCEPT** | `story_reboot_ch10.py` skipped Frostwick after `:cover`, granting both town and Plate. | **DONE (`PF-59`, `4bb3d30`):** Frostwick asked on every road; Reid's return is its own deed (`:rb_ch10_reid_back`); voiced replacement lines in Step-3 scriptbook. |
| 1.3a | Ruin is an unfair trap with no signal | **PUSH BACK** | Ruin is a deliberate consent route (explicit Vex offers + Ch12 throne claim). Reuben: *"a culmination of bad decisions."* Opposite of Reborn's hidden good ending. | **Rejected (keep consent design);** mitigated via *The Roads Not Taken* (`Core 100`). |
| 1.3b | Nothing happens when you take a Vex offer | **PARTIAL** | Meter stays hidden by design; harm must show through people in the next chapter. | **Tracked (`PF-39` / Step 4):** Every Vex offer gets a visible next-chapter consequence in Ruin expansion. |
| 1.3c | `ROUTES_FOUR` breaks threshold arithmetic | **STALE** | v8 uses `079` unchanged. | — |
| 1.3d | Add a "roads not taken" screen after the ending | **ACCEPT** | 200h games aren't replayed blind; reveals the shape of missed paths without spoiling gates. | **DONE (`ce006b0`, Core 100):** Built by Claude; title + 15 fork names voiced in `PF-64` / Step-3 scriptbook. |
| 1.4a | Watch/Hearths/Reckoning finales bench the player | **STALE** | `ROUTES_FOUR` only; in v8 you fight Orin & The Eighteen on every route. | — |
| 1.4b | Others still decide 3A/3B in v8 | **ACCEPT (extended)** | 3B resolved via Ilana acting alone. | **Planned (Step 5 / Route III):** Player's act decides 3B. |
| 1.4c | Small-world destiny; Wenlow plant | **STALE** | Pre-reboot story only. | **DONE:** Bannered. |
| 1.5 | Ilana has function, not arc | **ACCEPT** | Built: 59 lines, all fixer, zero Antumbra tie. | **READY TO WIRE (`PF-62`):** Gravenmoor origin, want, Ch9 turn (`ANSWERS_66_2.md` §2.1), and all 4 early scenes (Ch1/4/6/8) written in Step-3 scriptbook. |
| 1.6a | "Rightful" finalist last in only 51% of stories | **ACCEPT diagnosis, PUSH BACK on fix** | Forcing the finalist in ≥90% breaks Reuben's 12-23 lock against a default Champion. | **DONE (`PF-51`, `1ba0da3` & `4bb3d30`):** Reframed as "who your road points to" (52.4%); dynamic web kept. |
| 1.6b | Harlan can be a round-one wall | **ACCEPT** | 0%–3% prepared in R1/R2 (`FESTIVAL_WEB.md`). | **DONE (`PF-51`, `1ba0da3`):** Harlan kept out of your opening quarter (earliest meeting is semi-final). |
| 1.6c | Love & anger both summon entrants; friends arrive angry | **PARTIAL** | Rule holds ("fondness comes to test you, anger to beat you"), but game never states it aloud. | **Tracked (`PF-40`, unblocked):** State aloud when voicing `084_FestivalWeb_Words.rb`. |
| 1.6d | Three climaxes back to back | **ACCEPT** | War → Festival → Crucible runs breathless. | **Planned (`PF-52` / Step 3):** Festival framed as false summit + quiet Coronation Road camp breather after Ch18. |
| 1.7a | Bombshell stacking; secrets clumped | **STALE** | Pre-reboot `CHAPTER_BEATS` / `09_MYSTERIES` only. | **DONE:** Bannered. |
| 1.7b | Orin's sin arrives late as Ch17 logs | **ACCEPT** | Built Route I leaned on Celestine's logs. | **Planned (`PF-62` / Step 3):** Physical evidence in Ch1, Ch6, Ch12 so Ch17 confirms rather than info-dumps. |
| 1.7c | Core facts locked to one route | **PARTIAL** | `ROUTES_FOUR` mirror facts are **STALE**; v8's Gate-blast order was Route-III-only. | **Ruled (`ANSWERS_66_2.md` §4.4):** Gate-blast order is shared across routes; meaning changes per route. |
| 1.8a | Voices converge late | **PARTIAL (measured)** | Average line climbs ~70 → ~90 chars; theme words hit 27% in Ch18. Em-dashes run 28–50% from Ch1 (house habit, not late drift). | **Tracked (`PF-57`) + Craft Study:** Blind attribution test + theme-word diet in every `PF-52` pass; boosted by `research/CHARACTER_INTERACTION_CRAFT_STUDY.md`. |
| 1.8b | Finale is thin; endings are synopses | **ACCEPT** | Built Ch20: 41–50 lines; 3× `"I STILL owe you a rematch"` repeat; empty Ruin epilogue. | **ACTIVE (`PF-62` / `PF-52`):** 1E solo vanguard built (`bf9823c`); full Ch20 Altar actions, distinct pier epilogues, and Ruin pier beat delivered in Step-3 scriptbook. Ch18 (26 lines) & Ch14 (31 lines) queued next (`REVIEW 73.7`). |
| 1.8c | Map IDs in spoken lines | **PARTIAL** | 9 in script docs, 0 in built map events. | **Tracked (`PF-52`):** Clean during script syncs. |
| 1.8d | Line-length standards conflict (150 / 105 / 95) | **ACCEPT** | Three docs gave three limits; 523 built lines exceeded 95 (91 over 105). | **DONE (`PF-56`, `4bb3d30`):** 95 chars / 2 lines locked in both docs + enforced by `tools/audit/line_length.py` on all new/edited lines. |
| 1.8e | Ruin's best lines are stage directions | **ACCEPT** | Narration rule prevents prose boxes from showing. | **Tracked (`PF-39` / Step 4):** Convert to physical staging + NPC reactions. |
| 1.8f | Silent player is told their motive | **PARTIAL** | `story_reboot_ch12.py:67` is Orin's accusation (antagonist misreading you), not narration. | **Keep as Orin's misreading;** contrast with how others read you. |
| 1.8g | `15_COMEDY.md` is pre-reboot | **ACCEPT** | — | **DONE:** Bannered. |
| 1.8h | "200 hours" counts templates; no story floor | **ACCEPT (nuanced)** | Template errands/puzzles aren't padding (standard for Reborn/Rejuv), but shouldn't be lumped with authored story. | **DONE (`PF-53`, `0c9d26d`):** `CONTENT_BY_CHAPTER.md` splits 129 written quests vs 126 errands, 61 written puzzles vs 121 boxes; `DENSITY_STANDARD.md` adds 80-line/6-scene/6-speaker floor (`story_by_chapter.py`). |
| 1.9a | Endings are an unsignposted Ch20 menu | **ACCEPT** | `ch20.py:165`. | **DONE (`PF-59`, `b5455ba`):** Menu deleted; `Core 099` (`Beliefs.lead`) picks the ending directly (`:land` 1A / `:people` 1B / `:sums` 1C). |
| 1.9b | Completionist best endings; debt paid everywhere | **STALE** | `ROUTES_FOUR` only; v8 has no debt. 1E is a mastery overlay, not a locked true ending. | — |
| 1.9c | The Eighteen has no field | **ACCEPT** | Bare floor due to Prism Arena retyping Multitype. | **DONE (`PF-60`, `bebfaba`):** *The Altar Floor* (`Field Effects 150`, 3 stages, Multitype exempt, player counterplay). Backdrop (`PF-63`) on Gemini Art; 5 lines voiced in Step-3 scriptbook. |
| 1.9d | Arceus's role varies; 17 Plates vs 18 types | **ACCEPT** | No in-game line explained 17 vs 18. | **DONE / READY TO WIRE (`REVIEW 71.2 #7`):** One-sentence thesis locked in World Bible; 79-char Altar line in Step-3 scriptbook. |
| 1.9e | Ruin is fights, not story | **ACCEPT** | Built Ruin Ch17–18 were sparse. | **Unblocked (`PF-39`, Step 4):** Dr. Solis walks with Ruin player from Ch15 (`ANSWERS_66_2.md` §2.5). |
| 1.9f | One post-game for incompatible endings | **ACCEPT** | 4B opening Glass Horizon broke Ruin's weight. | **DONE (`PF-04` / `PF-61`):** 4A & 4B are `:bad` (no post-game); card updated to *"Empty Plinth — No Road Back"*. |
| Keep | Vex offers, throne consent, deed lines, self-audits; cast size | **PARTIAL** | Keep all four strengths; keep 18 Wardens, formalize rotation. | **DONE:** Rotation table in `ANSWERS_66_2.md` §4.7. |

---

## 2. Difficulty (§2 of the review — Claude's lane + Gemini verification)

| # | Claim | Verdict | Evidence & Post-Review Resolution | Status |
|---|---|---|---|---|
| 2.0a | Standard Bag cap on bosses | **ACCEPT + deeper bug found** | Gemini found `004_Difficulty.rb:139` skipped `DIRECTOR_`, `DOCTOR_`, `FIXER_`, `COMMANDER_`, `CAPTAIN_`, and *The Eighteen* (`PF-55`). | **DONE (`b5455ba`):** Cap reads boss register + `run_bag_cap.rb` verifies 245 cast sheets + all 3 Eighteen teams. |
| 2.0b | 87% of Hard variants share species/items; story bosses +1 level only | **ACCEPT** | Verified 920/1,055 (87.2%); 55/55 story bosses kept species/items. | **DONE (`PF-45`, `fbfe7e3` & `9240ec1`):** Hard = roles, not numbers across **67 story bosses + 141 Festival/Quorum/cairn sheets**, enforced by `tools/audit/hard_roles.py --check`. |
| 2.0c | Standard ate Hard's lunch everywhere | **PARTIAL** | All 17 Warden Hard sheets already differed; gap was story/Festival/Quorum bosses. | **DONE (`PF-45`):** Closed across all 208 boss sheets. |
| 2.0d | Act I prepared 0% leaves Hard nowhere to go | **STALE / MEASURED** | Old records used an outdated 11-25 catch list and predated boss bars/AI fixes. Re-measured with real `pokemon_by_badge.csv` (`design/HARD_ROLES.md`, REVIEW 73.3): **Dorian 84%, Tamsin 76%, Marisol 37%, Rook 22%** on Standard! | **DONE (`REVIEW 73.3`):** All Act I gyms sit cleanly above our 10% floor; nothing eased. |
| 2.1 | Setup-sweeper holes; Orin/Harlan/rivals/EVs | **ACCEPT** | Flat default 85 EVs across all stats on late bosses; Tessa/Mila leads backwards; setup-sweeper gaps. | **DONE (`PF-44`, `PF-45`, `68746053`, `fbfe7e3`, `9240ec1`):** Placed EVs on late bosses; Tessa/Mila leads fixed; Festival Wardens rebuilt for singles; setup answers added on Hard (and Standard >10%, preserving Magnus/Sigrun/Corvin Standard locks). |
| 2.2b | Odessa's Sunny Day play never fires | **STALE** | No Odessa sheet has Sunny Day. | Playbook bannered. |
| 2.2c | Attrition only in optional content; "Ruin half-heal" | **PARTIAL** | Half-heal was old-story `038_RuinGauntlets.rb`, not reboot `134`. | — |
| 2.2d | Late teams break item curve | **PARTIAL** | `ITEM_CURVE.md` governs player items, though 54 Sitrus / 35 boosters on Lv90+ bosses was real. | **DONE (`PF-45` / `9240ec1`):** Late/Festival items upgraded for role play. |
| 2.2e | Boss AI limits; "known moves" comment | **ACCEPT** | Z-Moves fire reliably; switch prediction singles-only; `010:105` reads all 4 moves (matches Essentials v21.1). | **DONE (`4bb3d30`):** `010` comment corrected to match code. |
| 2.3-3 | Hard field starts at stage 2 | **PUSH BACK** | Identical Hard fights sit on Prism Arena or bare floor; Glitch/Deep Earth lack stages. High complexity, tiny payoff. | **Rejected.** |
| 2.3-6 | Hard half-heal attrition on finale | **PUSH BACK** | Finale is already 0–12% prepared healed (The Eighteen fixed from 18-Normal bug → **7 / 12 / 1%** on Altar Floor!). Half-heal on single-digit fights teaches nothing. | **Rejected.** |
| 2.3-7 | Calibrate Hard to 25–40% prepared | **PUSH BACK on band, ACCEPT method** | A 25–40% Hard target would make Hard *easier* than Standard on late bosses. Replaced with per-fight rule: **Hard ≤ Standard** + added tactical role (`hard_roles.py`). | **DONE (`PF-58` / `PF-45`).** |
| 2.3-alt | Move sigil bars & EVs off Standard onto Hard | **PUSH BACK** | Breaks Reuben's 12-21 lock ("we need both"). | **DONE (`PF-58`, REVIEW 71.5):** Sigil bars stay on Standard from Gym 5. |

---

## 3. Open Questions from `FEEDBACK_FOR_AGENTS.md` §4 (All 8 Resolved)

| # | Question | Resolution |
|---|---|---|
| 1 | Which canon ships? | **v8 *The Living Jewel*** (Reuben, REVIEW 68; `CANON.md` §3 + `story/00_WORLD_AND_STORY_BIBLE.md`). |
| 2 | Debt paid in every best ending? | **Moot** — belonged to retired `ROUTES_FOUR`. |
| 3 | Arceus: judge, victim, or lender? | **Giver who tests** (REVIEW 71.2 #7): *"Arceus gave Velmora the Jewel, and through The Eighteen it tests whether Velmora can hold what it was given."* |
| 4 | Festival: audit or tournament? | **Dynamic emotional audit, zero forced finalist**, Harlan kept out of opening quarter (`PF-51`, `1ba0da3`). |
| 5 | Hard identity & Standard Act I? | **Hard = roles, not numbers** (`PF-45`/`PF-58`), Hard ≤ Standard per fight; Act I Standard re-measured cleanly at 22–84% (`HARD_ROLES.md`); sigil bars stay from Gym 5. |
| 6 | Is "200 hours" honest? | **Authored vs templated split** in `CONTENT_BY_CHAPTER.md` (`PF-53`, `0c9d26d`): 129 written quests + 126 errands, 61 written puzzles + 121 boxes; market honestly as completionist vs story hours. |
| 7 | Ruin motive assigned to silent PC? | **Kept as Orin's misreading** (`ch12.py:67`), contrasted by how others read you. |
| 8 | Post-game per ending? | **Routes I–III open Glass Horizon** (Cap 100); **Ruin (`4A` & `4B`) = `:bad`, no post-game** (`PF-04`/`PF-61`). |

---

## 4. Top-10 Actions (`FEEDBACK_FOR_AGENTS.md` §3) Status Ledger

| # | Reviewer Action | Verdict | Current Status (`a099525` + REVIEW 74) |
|---|---|---|---|
| 1 | Freeze canon bible; banner superseded docs; reconcile packet | **ACCEPT** | **DONE** — `CANON.md`, 43 `story/` banners (`PF-49`), clean **`story/00_WORLD_AND_STORY_BIBLE.md`**, updated v8 packet (`51,030` histories). |
| 2 | Write Ch19–20 + endings + Ruin Ch17–18 as full scenes | **ACCEPT** | **IN PROGRESS (`PF-62` / `PF-52` / `PF-39`)** — 1E built (`bf9823c`), Ch20 Altar actions + distinct pier epilogues + Ruin pier beat written in Step-3 scriptbook; Ch18 (26 lines) & Ch14 (31 lines) queued next (`REVIEW 73.7`), then Step 4 Ruin. |
| 3 | Diegetic philosophy feedback by Ch4/Ch8; make land active | **ACCEPT** | **READY TO WIRE (`PF-50`)** — Claude built `story_zzz_drift.py` hooks; Gemini wrote all 8 Tessa lines + reworded the 6 "stand back" land choices as acts with a cost in Step-3 scriptbook. |
| 4 | Ilana arc or demotion | **ACCEPT (arc)** | **READY TO WIRE (`PF-62`)** — Gravenmoor origin, want, Ch9 turn (`ANSWERS_66_2.md` §2.1) + all 4 early scenes (Ch1/4/6/8) written in Step-3 scriptbook. |
| 5 | Festival final guarantee or reframe | **PARTIAL** | **DONE (`PF-51`, `1ba0da3`)** — Reframed (no "ought"); Harlan kept out of opening quarter; dynamic final preserved per Reuben's 12-23 lock. |
| 6 | Normalise late-boss training/items; Hard differs by role | **ACCEPT** | **DONE (`PF-44`, `PF-45`, `fbfe7e3`, `9240ec1`)** — 208 boss sheets upgraded to role-based Hard + placed EVs (`hard_roles.py --check`). |
| 7 | Fix Act I walls; recalibrate to 30–70% / 25–40% | **PARTIAL (re-measured)** | **DONE (`REVIEW 73.3`)** — Old 0% numbers were from an obsolete catch list. Real Act I Standard is **84 / 76 / 37 / 22%** (`HARD_ROLES.md`). Rejected 25–40% Hard band in favor of Hard ≤ Standard per fight. |
| 8 | Hard stage-2 fields, AI tweaks, Hard half-heal attrition | **PUSH BACK** | **Rejected** stage-2 fields and Hard half-heals (`§2` above). Setup-denial & role AI handled via `PF-44`/`PF-45`. |
| 9 | Dialogue pass 2: voice, comedy, dev-text, line length | **ACCEPT** | **IN PROGRESS** — Line-length law **DONE** (`PF-56`, `line_length.py`, 95/2). Voice convergence (`PF-57`), primary-source interaction craft (`research/CHARACTER_INTERACTION_CRAFT_STUDY.md`), and sparing profanity pass active now. |
| 10 | Honest content accounting + density floor for story | **ACCEPT** | **DONE (`PF-53`, `0c9d26d`)** — `CONTENT_BY_CHAPTER.md` splits written vs templated; `DENSITY_STANDARD.md` enforces 80-line/6-scene/6-speaker floor (`story_by_chapter.py`). |
