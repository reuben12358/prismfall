# Pokémon Prismfall — External Story Feedback v2 (for agents)

**Date:** 2026-12-28 · **Basis:** read-only review of `origin/main` at `24f2c60` (61 commits since the Dec 26 audit baseline `c79199c`); no repo code/scripts executed. Read: `CANON.md`, `story/00_WORLD_AND_STORY_BIBLE.md`, `docs/STORY_REVIEW_PACKET_V8.md`, `design/ENDINGS.md`, `design/WHO_YOU_BECOME.md`, `design/FESTIVAL_WEB.md`, `design/DENSITY_STANDARD.md`, `design/CONTENT_BY_CHAPTER.md`, Step-3 Scriptbook (`gemini_recommends/2026-12-27_v9-step3-scriptbook/SCRIPTBOOK.md`, via `git show`), and commit history (`92cecf3`, `de7311b`, `b5455ba`, `4bb3d30`, `1ba0da3`, `ce006b0`, `bf9823c`, `bebfaba`, `0c9d26d`, `472e442`, `dcfe4a6`, `37ef942`).
**Creator's brief (unchanged):** story first, feedback valid to hand to the agents building it. Severity: P0 = blocks coherent work, P1 = will hurt players/reviewers, P2 = polish.

---

## 0. Headline verdict

The Dec 26 P0 is genuinely addressed: canon is frozen, v8 *The Living Jewel* is declared the shipping story, superseded layers are bannered, and several P1s (philosophy feedback, active land choices, Ilana's want, Festival seeding, ending scenes, story-density floor, honest content accounting) have landed in design and partly on maps. That is real progress in two days.

The risk has moved. It is no longer "which game are we building?" — it is **specification drift inside v8 itself, and combinatorial scope**: packet, Bible, and built-game docs already disagree on ending names, post-game access, the Eighteen's field, and what is wired; Routes II/III are still unbuilt while promising to preserve every shared choice from inside two different factions; and nine endings are being audited to decimal places over random histories while the thing that decides whether any of it lands — a player understanding, in the moment, who they are becoming — still rests on two Tessa speeches. Freeze the v8 spec, prove Route II or cut it, and spend the next pass on legibility in play, not more endings.

---

## 1. What changed since Dec 26 — prior issues, scored

| Dec 26 finding | Status now | Evidence |
|---|---|---|
| [P0] Three canons, packet ≠ repo | **Addressed** | `CANON.md` §2 built reboot / §3 v8 ships (Reuben's ruling, `92cecf3`) / §4–5 superseded; `story/` bannered (`de7311b`); World Bible as living canon (`472e442`) |
| [P1] Philosophy illegible, no feedback | **Partly** | Tessa drift lines after Ch4/Ch8 wired (`dcfe4a6`, Scriptbook §A.1); land answers rewritten as costly acts (PF-65, `WHO_YOU_BECOME.md` "Changed again") |
| [P1] Covering for Reid = free/right | **Addressed** | Frostwick asked on every road; Reid's return is its own deed (`b5455ba`, `4bb3d30`) |
| [P1] Ending menu / gated third way | **Changed, new risk** | No menu: `Beliefs.lead` picks ending (Core 099); throne weight 3→2 + pre-throne tie-break; 3-way flips 27.0%→5.4% (`WHO_YOU_BECOME.md`) |
| [P1] Ilana = function, no arc | **Partly** | Gravenmoor birth, Gate-blast want, sincerely wrong in Ch8, Ch1/4/6/8 scenes wired (`dcfe4a6`, Scriptbook §B) — see §2.4 |
| [P1] Festival coin-flip climax | **Partly** | Declared false summit + camp breather; Harlan kept out of your quarter (`1ba0da3`, `FESTIVAL_WEB.md:186-200`); final still emergent by design |
| [P1] Thin finale/endings, synopsis endings | **Partly** | Route I Ch20 acts + distinct pier epilogues + 1D/1E wired (`dcfe4a6`, Scriptbook §D); Routes II/III finales still paper |
| [P1] Ruin discoverability | **Partly** | *The Roads Not Taken* post-epilogue page (`ce006b0`, Core 100) — post-hoc, see §2.3 |
| [P2] 17 Plates vs 18, Arceus role | **Addressed** | One-sentence thesis + Normal-is-Arceus's-own altar line (Bible §1.2); Altar Floor field replaces `field="none"` (`bebfaba`, `THE_EIGHTEEN.md:23`) |
| [P2] No story density floor; 200h accounting | **Addressed** | ≥80 lines / ≥6 scenes floor (`DENSITY_STANDARD.md:17-25`); written-vs-planned split; main story honestly counted at 22,751 words ≈1.5–2h reading (`CONTENT_BY_CHAPTER.md:87`) |
| [P2] Dialogue voice / line length | **Partly** | One ≤95-char law, blind-attribution rule, theme-word diet, profanity tiers (Bible §4; `4bb3d30`) — see §2.7 |

**Not yet touched:** Routes II/III construction; Ch18→19→20 triple-climax pacing (mitigated, not solved); cast-size rotation; Ruin scene volume on the new 4A/4B shape.

---

## 2. Story critique of the current (v8) design

### 2.1 [P0] v8 is drifting inside itself — one spec, or canon work restarts

The freeze worked; the frozen thing is already forking. Examples, all on `origin/main` today:

- **Ending names:** Bible §5 has 1A Open Sky / 1B Seven Hearths / 1C Quiet Vigil; packet §4 has 1A Living Migration / 1B Eighteenth Altar / 1C Borrowed Crown for the same slots. Scriptbook header says built card names win "for clean parity" — the packet was not updated to match.
- **4B post-game:** Bible §5 says 4B has no post-game; packet §5 matrix says 4B opens Glass Horizon ("or `:bad` per creator"). `CANON.md` §3 says 4B has no post-game. Three docs, two answers, one undecided parenthetical in the document meant for external reviewers.
- **The Eighteen's field:** packet hard-lock #7 and §4 still say `field = "none"`; Bible §5 and `THE_EIGHTEEN.md:23` say Altar Floor (built, `bebfaba`). A reviewer critiquing the packet is critiquing a boss that no longer exists.
- **What is wired:** packet header says Step-3 scenes are "not wired yet"; `dcfe4a6` wired them. Packet §0 table still describes the ending menu and throne weight 3 as built reality.
- **Authority stack:** Bible says "CANON.md + live code + REVIEW 71+ win"; CANON §3 says REVIEW 71 > ANSWERS_66_2 > proposal. REVIEW is a changelog of rulings, not a spec — an agent implementing Route III must reconstruct intent from review threads. That is how the three-canons problem started.

**Fix:** one `V8_SPEC.md` (routes, gates, endings, names, post-game matrix) that packet and Bible *quote*, generated or checked against code constants where possible. REVIEW stays history. Every number in the packet either matches the spec or is deleted.

### 2.2 [P1] Routes II and III: the promise is the problem

Each route "owns three chapters" but preserves every shared choice, re-staged from inside a faction (packet §4: all 8 post-Ch5 choices on Route II, all 5 post-Ch9 on Route III, all 18 Gyms everywhere). That is not three chapters of work per route; it is a second and third staging of Acts II–IV with different companion allegiances, plus route finales. The audit percentages (51,030 histories) measure reachability of *tallies*, not whether those scenes exist or cohere.

- **Route II vs. `:sums` ending overlap** is the sharpest version: a Route I sums player already gets the Quiet Vigil — standing the watch beside Harlan. Route II must justify itself as a different *experience* (friends as antagonists, auditing from inside), not a different ending card. Its entry gate (`sums >= 3` in Act I, 24.9% of random histories) locks the route on three early choices, before the philosophy it supposedly expresses has been tested by Reid's bridge, Frostwick, or the throne. Early lock + preserved choices = the player is sorted before they know who they are, then asked to keep answering as if unsorted.
- **Route III's gate is inverted:** belief requirement (`land+people >= 5`, ~69% of histories) barely selects anyone, while the real gate is finding ≥2 of 3 optional Act I anomaly sightings. So Route III access is mostly *exploration luck in Act I*, discovered at Ch9 — exactly the missable-content trap the Dec 26 review flagged for Ruin, now attached to the Ilana route. A player who role-played land/people perfectly but walked past a tide cave gets no invite and no signal why.
- **Mutual exclusion II/III** (packet §5) means the two most expensive routes can never be compared in one run, and Ruin overrides both at Ch12 — three routes' worth of Ch13–20 staging, each seen by a minority of players, in a game whose main story is ~2 hours of reading spread over a completionist-length runtime. Almost nobody replays this blind. *Roads Not Taken* helps discovery; it does not amortise construction.

**Fix:** build Route I to finished quality (already the plan), then prototype Route II's Ch5+Ch15 only and playtest whether it feels different from sums-Route-I. If not, cut II and fold its best beats (Orin's early confession, Harlan's warning, friends opposing cordons) into Route I sums. For III, make anomaly sightings required-path or signposted (Ilana/Ysolde/Ilsa on the road, not in optional caves), or drop the count to ≥1 with the belief gate doing the selecting.

### 2.3 [P1] Choice legibility: better, still back-loaded

Drift lines after Ch4/Ch8 are the right idea. Three problems remain:

1. **Only Tessa, only twice, same cadence.** All eight drift lines are Tessa delivering a two-box thesis about you. By Ch8 the player has made ~6 weighed choices; the feedback names a pattern but offers no chance to *respond* — no companion argues back, nobody disagrees with Tessa's read. Compare Vex's offers, still the standard: consequence you meet, not summary you're told.
2. **The land drift lines contradict the land redesign.** PF-65 made land answers active acts, but Tessa still describes land as "handing the call back" / "refusing to play boss" (Scriptbook §A.1). The one place the game explains your philosophy teaches the old, passive version of it.
3. **No-menu endings trade one illegibility for another.** Removing the menu is thematically right ("who you became picks"), but combined with hidden tallies it risks the ending feeling *assigned*: a player 38/36/26-adjacent who drifted sums on two coin-flip choices gets the Vigil and may not recognise themselves in it. The throne still flips the lead in 33.9% of histories (packet §3) — one choice at Ch12 outweighing eleven. *Roads Not Taken* explains afterwards; explanation after the credits is not agency. What is missing is a Ch12/Ch19 mirror moment where the game shows its read and lets the player confirm or defy it at a cost — defiance being the most characterful choice in the whole design, currently unavailable.

Also: percentages over *random* histories (38/36/26) are being used as balance evidence. Real players role-play, pick the kind option, or pick the efficient one; the distribution that matters is playtesters', and sums-as-competent-play will still over-recruit. Stop citing random-history splits as if they were player splits.

### 2.4 [P1] Ilana: a want, but still no relationship

The four early scenes give Ilana a birthplace, a secret, and a sincere error in Ch8 — real improvement. But three of the four are sightings/overheard beats where she does not interact with the player as a person (back turned Ch1, courier handoff Ch6), and her want (Gravenmoor survives, Gates never blasted) is still a plot function: it is *about the route*, not about anything she would want if Antumbra didn't exist. She has no Pokémon the player can read her through (the hospice Shuppet pointedly never joins anyone), no scene where she is kind, petty, funny, or wrong about something small. Route III asks the player to follow her at Ch9 and potentially watch her lock herself inside the conduit in 3B — that sacrifice only lands if the player has a relationship to lose, not a dossier.

**Fix:** one required, playable Ilana scene before Ch9 where she needs something from the player that is not Directorate business, and one where her Pokémon (give her one with a visible bond) contradicts her fixer mask. If 3B stays, her choice must be *hers* against the player's available alternative, not a tally outcome (`zygarde || turned_out>=2`) deciding whether she lives.

### 2.5 [P1] Endings: acts are good; gates and overrides fight the theme

Route I endings now have distinct player acts (unbind / empty Ball on the plinth / ground the gauges) and distinct piers — the strongest single improvement since Dec 26. Against that:

- **1E Eighteenth Door** gates a solo breach (send your partner away, fight Solis+Ilana alone, no rest) behind a completionist checklist (all 3 towns + honest bridge + Astrid's respect, 5.1%). Thematically it rewards the most communal playthrough with *abandoning your partner to fight alone* — the exact "I'll do it myself" pattern `WHO_YOU_BECOME.md` notes the game otherwise punishes with death. As a secret boss it's fine; as the mythic overlay on the people ending it argues against the ending it decorates.
- **1D Empty Ring** (2.9%) overrides whichever philosophy ending was earned because nobody turned out in Ch16. A land player who consistently left towns to themselves is precisely who might have nobody turn out — the override can punish the philosophy it then replaces.
- **4B Unforgiven Dawn** still undercuts 4A: if Ruin can be pulled back by pre-Ruin kindness tallies + two dialogue answers, 4A's horror ("nothing happens when you do it" until it does) becomes a fail state for insufficient bonding rather than the route's thesis. And its post-game status is literally undecided between docs (§2.1). Decide what Ruin *means*: irreversible (4A only, 4B as epilogue variation with no post-game) or redeemable (then Vex's offers need visible cost earlier, so redemption is from something the player felt).
- **The Eighteen closes every route identically.** After four different Ch20s, all roads end in the same god-exam with voice waves. The Altar Floor and the Normal line help, but structurally the route climax (Orin, Roman, Harlan, rivals) is demoted to a preliminary for a boss whose verdict doesn't vary by philosophy. If Arceus "tests whether Velmora can hold what it was given," the test should read the answer differently for land/people/sums/Ruin — even one phase, one team slot, or one refusal option per philosophy.

### 2.6 [P2] Pacing and cast: mitigated, not solved

Ch18 war → Ch19 Festival → Ch20 assault/Orin/Eighteen remains three climaxes in a row; declaring the Festival a false summit and adding the camp breather (`dcfe4a6`) is honest framing, but a 16-trainer bracket at cap 95 with shield bars is not a false summit in *playtime* — it is the longest fight sequence in the game, immediately before the finale gauntlet. Consider bracket size or heal/attrition shape so Ch19 reads as summit-that-wasn't in hours, not just in script.

Orin's sin now surfaces as physical evidence in Ch1/Ch6/Ch12 before Celestine's Ch17 logs (Bible §4) — good, keep. Harlan/Zygarde and Antumbra still arrive as late exposition on Route I; Route III players get the seam early, Route I players get Giratina tearing Gravenmoor's floor in Ch14 with comparatively little setup. One required Antumbra beat on the shared road before Ch12 would pay for Ch14 on every route.

Cast rotation is unchanged: 18 Wardens + 7 crowns + factions + 5 companions, with density floor now measuring lines but not *presence*. Juno, Roman, and Mila each own a route-adjacent function (Verdance, Route II, broadcast/Frostwick) — on routes where that function isn't live, they risk vanishing for chapters. The floor should count companion scenes per chapter, not just lines.

### 2.7 [P2] Dialogue: law is good, voice still converging at the top

≤95 chars, blind-attribution rule, theme-word diet, and profanity tiers are exactly the right instruments. Sampled Step-3 lines still show the old failure in miniature: Tessa's eight drift lines share one rhythm (observation, then warning), and the profanity pass upgrades lines by inserting a swear into the same thesis sentence rather than changing what the character notices. Profanity budget (15–22 drops) is a fine guardrail; as a *pass* it risks becoming the new em-dash — a marker applied to lines instead of voice written into them. Blind-test the drift lines and Ch19/20 lines with names covered, per your own rule, and publish the attribution rate in the density audit. Comedy is still absent from the late game in everything sampled; one light beat per late chapter would do more for voice separation than another profanity tier.

### 2.8 Pokémon-universe fit: strongest where it's literal, weakest where it's metaphor

Earning it: fields as Plate-saturated geography; the moths, Kyogre-after-the-fight, and Zygarde-at-the-throne choices (decisions *about* Pokémon); the empty Ball on the eighteenth plinth; wild Pokémon recoiling from the Ruin player and grass that won't stir — Ruin's best beats are ecological, not political. Not yet earning it: the ledger/sums/oversight vocabulary, Crucible-as-power-grid, and Gate-blast standing orders are human-institution politics with Plates as the resource; companions' bonds with their own Pokémon are asserted (ace breaks, shield lines) more than dramatised; and the hard lock "story never reads party species" — correct as anti-frustration — means the player's own partner, the emotional centre of any Pokémon story, is structurally invisible except when sent away in 1E. One partner beat that reads *that you have a partner* (not which species) at Ch12 or Ch20 would close the loop the empty Ball opens.

---

## 3. Top prioritised improvements (agent-ready)

1. **[P0] Single v8 spec; packet/Bible quote it.** *Accept:* ending names, 4B post-game, Eighteen field, route gates identical in `CANON.md`, Bible, packet, `ENDINGS.md`; packet §0 built-vs-ships table regenerated from current code; REVIEW cited as history only.
2. **[P1] Prove or cut Route II; fix Route III gate.** *Accept:* Route II Ch5+Ch15 prototype playtested against sums-Route-I with a written keep/cut decision; Route III anomalies on required path/signposted or gate rebalanced so belief, not exploration luck, selects.
3. **[P1] Mirror moment before the ending is assigned.** *Accept:* Ch12 or Ch19 scene where the game's read of the player is shown diegetically and can be confirmed or defied at cost; land drift lines rewritten to match active-land design; drift feedback from ≥2 companions who disagree.
4. **[P1] Ilana relationship scenes.** *Accept:* ≥1 required pre-Ch9 scene where Ilana wants something non-Directorate from the player; her Pokémon bond visible; 3B outcome decided by her choice vs. a player alternative, not tally alone.
5. **[P1] Decide Ruin's meaning; fix 1D/1E theme conflicts.** *Accept:* 4B post-game decided in spec; 1E reframed so communal play isn't rewarded with solo partner-abandonment (or explicitly framed as the flaw it is); 1D cannot override a land ending earned by the same behaviour that caused it.
6. **[P1] Eighteen reads the philosophy.** *Accept:* at least one phase/team/option varies by lead belief and Ruin; route climax not demoted to preliminary.
7. **[P2] Festival playtime + companion-presence floor.** *Accept:* Ch19 bracket sized so false summit is true in hours; density audit reports companion scenes/chapter and blind voice-attribution rate for late lines.
8. **[P2] Partner beat + shared-road Antumbra setup.** *Accept:* one species-agnostic partner scene at Ch12/Ch20; one required Antumbra beat before Ch12 on all routes.

## 4. Open questions for Reuben

1. Route II: is the inside-the-Accord experience worth its staging cost if sums-Route-I already ends at the Vigil — or should its best beats fold into Route I?
2. Ruin: irreversible (4A is the point) or redeemable (4B)? And does 4B open the post-game — Bible and packet currently disagree.
3. No-menu endings: are you comfortable with a player feeling *assigned* an ending, or do you want the mirror/defy moment before Ch20?
4. 1E: secret-boss reward, or should the most communal route's mythic beat involve the partner and towns instead of soloing?
5. Festival: false summit in script but longest gauntlet in playtime — shrink the bracket, or embrace it as the real climax and shorten Ch20?
6. Ilana in 3B: should her survival ever be a tally outcome, or always her choice against yours?

---

*Keep:* canon freeze discipline; ending acts and piers; active-land rewrite; Reid/Frostwick fix; Altar Floor + Normal line; density floor and honest word count; Roads Not Taken; Ruin's ecological recoil. The design is now coherent enough that its remaining problems are the expensive kind — scope, legibility, and theme — which is progress worth protecting from further ending-count growth.*
