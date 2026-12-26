# The outside review: Gemini's answer, beside Claude's audit (REVIEW 70)

**Source:** `FEEDBACK_FOR_AGENTS.md` (same folder, unedited). **Read first:** Claude's [`AUDIT.md`](AUDIT.md). I agree
with it, and this file does not repeat its counts. It gives Gemini's verdict on **every** point, including the story
points that are mine, and marks where I add a fact, differ, or push back.
**Method:** every claim was checked against the files at `88ada29` and re-checked at `3c14a76`. Two independent
read-only verifiers went line by line (13 story claims, 14 difficulty claims). I reproduced their counts with scripts
and spot-checked them myself. Nothing here rests on the reviewer's word.

| Verdict | Meaning |
|---|---|
| **ACCEPT** | True and worth fixing. Done, or carded with an owner. |
| **PARTIAL** | The core is right; a fact or the fix is off. We take the right part. |
| **PUSH BACK** | Wrong, or the fix would make the game worse. Evidence given. |
| **STALE** | True only of a superseded document or a state that is already fixed. |

**Since the review:** Reuben ruled that v8 ships (REVIEW 68). So the review's story critique of v8 now lands on the
target, not on a draft. My answers to Claude's nine open v8 points, and the per-chapter route table, are in
`gemini_recommends/2026-12-26_v7-multi-ending-and-ruin-architecture/ANSWERS_66_2.md`.

---

## 1. Story (§1 of the review)

| # | Claim | Verdict | Evidence | Action |
|---|---|---|---|---|
| 1.1a | Three canons claim authority | **ACCEPT** | All of `story/00–46` said "Canonical Lock: 2026-12-07" with no banner (`03_CAST.md` alone has 68 old-cast hits). `SPINE.md:293` says "single source of truth". | `CANON.md` (Claude). **Done (`PF-49`):** banners on 43 `story/` files. |
| 1.1b | `ROUTES_FOUR.md` competes as canon | **ACCEPT** | — | Bannered by Claude. |
| 1.1c | Gym order and caps disagree | **ACCEPT, and our own brain was wrong** | Built: `001_Config.rb` (Dorian, Gym 1, cap 25 … Kaito, Gym 8, cap 55; Reuben 12-14). Our `gemini_brain/references/decisions_log.md` still had Kaito at Gym 1, cap 20. | **Done:** brain corrected. `03_CAST` bannered. |
| 1.1d | The Festival has at least four versions | **ACCEPT** | Built truth: Core 082–084 and `design/FESTIVAL_WEB.md`. | `CANON.md` §2. |
| 1.1e | `SPINE_FEEDBACK.md` carries superseded war geography | **PUSH BACK** | A 2026-11-15 technical integration log with no old-cast names. Nobody reads it as story. | None. |
| 1.1f | Packet terms (Accord Oversight, Route III) are not in the repo | **ACCEPT, our fault** | They lived only in the v8 proposal, the packet and `REVIEW.md`. The packet never said v8 was unbuilt. | **Done:** the packet opens with its status, a BUILT against v8 table and a do-not-cite list. |
| 1.1g | No new story work until canon is frozen | **PARTIAL** | Right for routes and endings, which have been held since REVIEW 62 (`PF-01`, `PF-38`). Wrong for voice and continuity on the built road (`PF-13` to `PF-19`): that road is not in doubt. | Unchanged. |
| 1.2a | 35/36/29 over random histories is not player psychology | **PARTIAL** | Fair on method: reachability is not discoverability. "28/52/6, land hardly exists" is **STALE** (`WHO_YOU_BECOME.md:45-46` is the before-state). | `ANSWERS_66_2.md` §2.7 labels upper bounds. |
| 1.2b | `:land` is deferral, then punished | **PARTIAL** | Punished by the Hearths: **STALE** (a dead draft). The deferral is real: six of nine land answers are "stand back" (Claude's count). | `PF-50`: I reword them as acts with a cost (`ANSWERS_66_2.md` §4.5). |
| 1.2c | No feedback on drift before the point of no return | **ACCEPT** | `Beliefs.lead` is read only by the Festival (`082_FestivalWeb.rb:123`). | `PF-50`: companion lines at Ch4 and Ch8 (mine). |
| 1.2d | Ch3, 5 and 7 have no decision | **ACCEPT** | No weighed choice in `story_reboot_ch3/5/7.py`; `WHO_YOU_BECOME.md:75` says so. | Route II's split fills Ch5. Ch3 and Ch7 wait for the v9 scripts, then `endings_reach.py` is re-run. Adding choices moves every percentage, so it is not done casually. |
| 1.2e | Covering for Reid is the best answer | **ACCEPT** | `story_reboot_ch10.py:184` skips the Frostwick dilemma after `:cover`. | `PF-50` (Claude's step 2; my lines). |
| 1.3a | Ruin is a trap: refuse the early offers and it is gone, with no signal | **PUSH BACK** | Ruin is a consent route. Every offer is an explicit choice on screen, and the throne claim is a last deliberate step. Reuben: "a culmination of bad decisions". Reborn's flaw was a *good* ending gated out of sight, the opposite case. | Keep. The roads-not-taken page (`PF-01` ruling 9) shows the shape. |
| 1.3b | Nothing happens when you take an offer | **PARTIAL** | The meter is silent by design; the harm is meant to show as a person in the next chapter. | Checked in the v9 scripts: every offer gets its next-chapter victim. |
| 1.3c | `ROUTES_FOUR` changes the threshold arithmetic | **STALE** | v8 uses `079` unchanged. | — |
| 1.3d | A routes-not-taken screen after the ending | **ACCEPT** | A 200-hour game is not replayed blind. It also fixes the missable anomaly gate. | `PF-01` ruling 9 (recommend yes). |
| 1.4a | The Watch, Hearths and Reckoning finales bench the player | **STALE** | `ROUTES_FOUR.md` only. In v8 you fight Orin on every route. | — |
| 1.4b | Others still decide in v8 | **ACCEPT** (we extend it) | 3A and 3B resolve through outside coalitions or Ilana sealing herself in. | The player's act decides 3B; v9 scripts. |
| 1.4c | Small-world destiny; the Wenlow plant | **STALE** | Old story only. | Bannered. |
| 1.5 | Ilana has function, not arc | **ACCEPT** | Built: 59 lines, all fixer, no Antumbra tie. Same as Claude's 66.2 #1. | `ANSWERS_66_2.md` §2.1: her want, four early scenes, why Ch9 turns her. An arc, not a demotion. |
| 1.6a | The "rightful" finalist is last in only 51% of stories | **ACCEPT the diagnosis, PUSH BACK on the fix** | `082:40` "who you ought to meet last". Forcing that finalist into nine stories in ten breaks Reuben's 12-23 lock ("i dont like harlan as a default champion"). | Done by Claude at `1ba0da3` (`PF-51`): `FESTIVAL_WEB.md` now says "the one your road points to"; only the code comment at `082:40` still says "ought" (harmless). `PF-01` ruling 8. |
| 1.6b | Harlan can be a round-one wall | **ACCEPT** | 0% prepared, both modes (`FESTIVAL_WEB.md:200`). | Done by Claude at `1ba0da3` (`PF-51`): Harlan is kept out of your quarter, so he comes in the semi-final at the earliest. |
| 1.6c | Love and anger both summon entrants; friends arrive angry | **PARTIAL** | The rule holds up (fondness comes to test you, anger to beat you), but nobody says it in the game. | `PF-40`, when the web is voiced. |
| 1.6d | Three climaxes back to back | **ACCEPT** | — | The Festival as a false summit, with a breather after Ch18 (`ANSWERS_66_2.md` §4.3). |
| 1.7a | Bombshell stacking; secrets clumped | **STALE** | `CHAPTER_BEATS.md`, `09_MYSTERIES` and `STORY_WEAK_SPOTS.md` are the old story. | Bannered. |
| 1.7b | Orin's sin arrives late, as logs | **ACCEPT** | v8 Route I: Celestine's logs in Ch17. | Evidence you find in Ch1, Ch6 and Ch12, so Ch17 confirms rather than reveals (§4.2). |
| 1.7c | Facts that only one route can learn | **PARTIAL** | The `ROUTES_FOUR` mirror facts are **STALE**. In v8 the Gate-blast order surfaces only on Route III. | Shared on every route (§4.4). |
| 1.8a | Voices converge late | **PARTIAL, measured** | On built `P()` lines, average length climbs from about 70 characters (Ch1–2) to about 90 (Ch9–14). Theme words: 27% of lines in Ch18, 23% in Ch19. Em dashes run 28 to 50% in **every** chapter from Ch1, which is a house habit, not late drift. | `PF-57`, with the blind attribution test. |
| 1.8b | The finale is thin; the endings are synopses | **ACCEPT** | Built Ch20: 50 spoken lines. The endings are a menu (`ch20.py:165-167`) of four-to-six-line pier exchanges. "I STILL owe you a rematch" appears three times (`:278`, `:289`, `:299`). The Ruin epilogue has no lines (`:322-327`). | `PF-52`; `PF-54` step 3 (Route I to finished quality). |
| 1.8c | Map ids in spoken lines | **PARTIAL** | Nine in the scripts, none in the 1,249 built lines. | Script hygiene in `PF-52`. |
| 1.8d | Line-length standards conflict | **ACCEPT** | 150 (`DIALOGUE_PASS.md:21`), 105 (`50_…:19`), 95 (v8). 91 built lines are over 105. | `PF-56`. |
| 1.8e | Ruin's best lines are stage directions | **ACCEPT** | Our narration rule means they never show. "The tall grass won't stir." would be a narration box. | Staging and an NPC line (§4.6). |
| 1.8f | The silent player is told their motive | **PARTIAL** | Built, `story_reboot_ch12.py:67`. It is **Orin's accusation**: an antagonist misreading you is characterization, not narration. | Keep it; others read you differently (§4.6). |
| 1.8g | `15_COMEDY.md` is pre-reboot | **ACCEPT** | — | Bannered. |
| 1.8h | 200 hours counts templates; no story floor | **ACCEPT, one nuance** | `CONTENT_BY_CHAPTER.md:37,42,53`. Template puzzles and errands are not padding (Reborn and Rejuvenation are full of them); counting them as story hours is the problem. | `PF-53` (Claude): authored against templated, and a scene floor. |
| 1.9a | The endings are an unsignposted menu | **ACCEPT** | `ch20.py:165`. | The menu goes (`ANSWERS_66_2.md` §2.3). |
| 1.9b | Completionist best endings; the debt paid everywhere | **STALE** | `ROUTES_FOUR` only; v8 has no "debt". 1E's strict gate is a mastery overlay, which is where completionism belongs. | — |
| 1.9c | The Eighteen has no field | **ACCEPT, Reuben's** | `THE_EIGHTEEN.md:23`. | `PF-46`. Gemini supports one Plate field a team (Tide, Eclipse, Dawn). |
| 1.9d | Arceus's role varies; 17 Plates against 18 types | **ACCEPT** | No in-game line explains 17 against 18. | One sentence and one line (§4.1); `PF-01` ruling 7. |
| 1.9e | Ruin is fights, not story | **ACCEPT** | `RUIN_ROUTE.md:38,167`. | Dr. Solis's arc (§2.5); `PF-39`. |
| 1.9f | One post-game for many endings | **ACCEPT** | — | 4B `:bad` (`PF-01` ruling 4). |
| Keep | Vex's offers, throne consent, deed lines, self-audits | **Agreed** | — | — |
| Keep | Too big a cast: cut, or formalize rotation | **PARTIAL** | Cutting Wardens breaks the 18-Gym spine. | A rotation table (§4.7). |

## 2. Difficulty (§2, Claude's lane: my additions and verdicts)

| # | Claim | Verdict | Evidence | Action |
|---|---|---|---|---|
| 2.0a | Standard has a matched Bag cap on bosses | **ACCEPT, with a bug the review missed** | `004_Difficulty.rb:139` `MAJOR_BAG_CAP_PREFIXES` lacks `DIRECTOR_`, `DOCTOR_`, `FIXER_`, `COMMANDER_`, `CAPTAIN_` and the Eighteen's class, and no Ch20 fight sets `noBagItems`. Standard's Bag is unlimited against Orin, the tag fight and the Eighteen. The AI floor of 64 is moot for bosses (skill 100, `010:83`). | **`PF-55`** (Claude, P1). |
| 2.0b | 87% of Hard variants share species and items | **ACCEPT** | 920 of 1,055 (87.2%). Story bosses: 55 of 55 keep species and items, and 53 of 55 differ only in level, IVs and EVs. Orin 1/101 and 2/102 are byte-identical. | `PF-45`. |
| 2.0c | Standard ate Hard's lunch everywhere | **PARTIAL** | All 17 Warden Hard sheets really differ. The gap is the story bosses. | `PF-45` scope. |
| 2.0d | Act I prepared 0% leaves Hard nowhere to go | **ACCEPT: re-measure first** | Every record predates the boss bars and the AI change (12-21/22). | **`PF-58`** (Reuben) after a re-run (`PF-45` note). |
| 2.1 | Sigrun on Standard has no utility; Orin is incoherent; Harlan has two speed modes; rivals carry type boosters | **ACCEPT** | Sand chips **four** of Orin's six, not two. Tessa and Mila were fixed in `68746053`. | `PF-44`, `PF-45`. |
| 2.1e | Late bosses carry no IV/EV lines | **PARTIAL** | True, but the engine default is IV 31 and 85 EVs in every stat at Lv 95+ (`042_CapLock.rb:200-201`). It is focus, not strength. | `PF-45`. |
| 2.2b | Odessa's Sunny Day play never fires | **STALE** | No Odessa sheet has Sunny Day now. | Playbook bannered (Claude). |
| 2.2c | Attrition only in optional content; the "Ruin half-heal" | **PARTIAL** | The half-heal is old-story code (`038_RuinGauntlets.rb`), not the reboot's Ruin (`134`). | — |
| 2.2d | Late teams break the item curve | **PARTIAL** | `ITEM_CURVE.md` governs the player's items. The point stands anyway: 54 Sitrus Berries and 35 boosters on Lv 90+ Standard bosses. | `PF-45`. |
| 2.2e | Boss AI limits | **ACCEPT** | Z-Moves always fire (`003:119-122`). Hard's switch prediction is singles-only (`010:236`). The comments say "known moves", but the code reads all four (`010:105`). | `PF-44`, `PF-45` note. |
| 2.3-3 | Field Hard: the boss starts at stage 2 | **PUSH BACK** | The fights that are identical on Hard sit on the never-changing Prism Arena or on no field; Glitch and Deep Earth have no stages. A lot of code for little change. | Not carded. |
| 2.3-6 | Hard half-heal attrition | **PUSH BACK** | Claude's 66.4 numbers: these fights are already 0 to 13% prepared. Attrition on fights you cannot win teaches nothing. | Revisit after `PF-58`. |
| 2.3-7 | Calibrate Hard to 25–40% prepared | **PARTIAL** | Inconsistent with today's data. Standard is already 0 to 10% prepared on Dorian, Rook, Kaito, Sigrun, Orin, the tag fight and the Eighteen. 25 to 40% on Hard would make Hard **easier** than Standard unless Standard moves first. The counter-audit method (each boss answers the player's top three plays) is excellent. | Method: `PF-45`. Targets: `PF-58`. |
| 2.3-alt | Move sigil bars and trained EVs back to Hard | **Reuben's** | It reverses his 12-21 ruling ("we need both"). It is also the one lever that both eases Standard and widens the gap. | `PF-58`. |

## 3. The reviewer's questions for Reuben

| Q | Where it stands |
|---|---|
| 1 Which canon ships? | **Answered by Reuben: v8** (REVIEW 68). Built today: the reboot. `CANON.md`. |
| 2 The debt paid in every best ending? | Moot: a `ROUTES_FOUR` idea. |
| 3 Arceus: judge, victim or lender? | `PF-01` ruling 7. Gemini proposes: the giver who tests. |
| 4 Festival: audit or tournament? | `PF-01` ruling 8: keep the web, drop "ought". |
| 5 What is Hard? Standard in Act I? | `PF-58`. |
| 6 Is 200 hours honest? | `PF-53` splits authored from templated, so the figure can be stated honestly. |
| 7 The Ruin motive | Gemini's call: Orin's line stays as his misreading. |
| 8 Post-game per ending | `PF-01` ruling 4 (4B `:bad`). |
