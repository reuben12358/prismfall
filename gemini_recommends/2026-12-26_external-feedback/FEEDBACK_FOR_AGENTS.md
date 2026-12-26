# Pokémon Prismfall — External Feedback for Agents

**Date:** 2026-12-26 · **Basis:** read-only audit of the cloned repo (design docs, story scripts, `pbs/trainers.txt`, difficulty/boss plugins as text; no code executed) + `docs/STORY_REVIEW_PACKET_V8.md`.
**Creator's brief:** story feedback first, before building everything; difficulty feedback welcome. Target: 200+ hour story-heavy fangame in the Reborn/Rejuvenation mould; late-game fights at Rejuv's Nym/Vitus / Kaina / Percival / Grief-gauntlet tier. Hard mode believed shelved — see §2.0, it isn't.

**How to use this doc:** §1 story, §2 difficulty/hard mode, §3 top-10 actions with acceptance criteria, §4 open questions for Reuben. Severity: P0 = blocks coherent work, P1 = will hurt players/reviewers, P2 = polish.

---

## 0. Headline verdict

The ideas are strong — Vex's incremental Ruin offers, Orin Vey, the Festival as emotional audit, field engine + boss bars + boss AI. The problem is not quality of ideas, it's **canon and finish**: the repo contains at least three generations of story claiming authority, the four-route design is explicitly unbuilt, late-game dialogue is outline-thin compared to Ch.1, and Standard difficulty has already absorbed Hard's design space so Hard barely differs where it matters. Fix canon first; everything else is unstable until then.

---

## 1. Story feedback

### 1.1 [P0] Three canons, one repo — freeze one bible

- **Old Voss/Valen/Kestrel story:** `design/SPINE.md`, `design/CHAPTER_BEATS.md`, `story/03_CAST.md`, `story/09_MYSTERIES_FORESHADOWING.md`, `story/10_CHOICES_ENDINGS.md`, `design/STORY_WEAK_SPOTS.md` (21 chapters, Wardens' Consent, Ruin via Game Over Ledger + silent seeds). Still labelled "Canonical Lock"; SPINE still calls itself "the single source of truth" (`design/SPINE.md:293`).
- **Reboot Orin/Harlan/Reid story (built):** `design/ENDINGS.md`, `design/RUIN_ROUTE.md`, `design/FESTIVAL_WEB.md`, `design/WHO_YOU_BECOME.md` (20 chapters, Vex tipping point, dynamic Festival, endings chosen at Ch.20).
- **Four-route redesign (unbuilt):** `design/ROUTES_FOUR.md:1` — "A DRAFT FOR REUBEN. Nothing here is built." Replaces `ROUTES.md`, `ENDINGS_WRITTEN.md`, `ENDINGS_PITCH.md`, part of `RUIN_OUTLINE.md` only "if he says yes."

These differ in protagonist origin, antagonist, rival, finale, Ruin unlock, ending logic. Even inside the old layer: gym order/caps disagree (`SPINE.md` Rev 29 Dorian G1 cap 25 vs `03_CAST.md` Kaito G1 cap 20); Festival path has ≥4 versions (SPINE L391 "LOCKED player path" vs Rev 3–6 vs `FESTIVAL_WEB.md` vs `ROUTES_FOUR.md`); `SPINE_FEEDBACK.md` still carries war-geography questions SPINE Rev 18 superseded. Continuity bugs from layering are already documented in `design/ACTS45_DIFFICULTY.md` (old scenes setting chapter numbers, old Festival altar live on reboot floor, etc.).

**Packet vs repo mismatch:** grep found **no "Accord Oversight" route and no Ilana/Antumbra route** in `design/*.md`/`story/*.md`. Repo routes are The Reckoning (sums/Roman), The Hearths (land/Tessa/Astrid), The Watch, Ruin. Ilana is Orin's fixer; Antumbra is Giratina's land (`ROUTES_FOUR.md:178`). Either the packet (v8) is newer than the repo — then version it and land the design — or correct the packet. Agents currently cannot tell which game they're building.

**Action:** one canon bible; every superseded doc gets a SUPERSEDED header naming its replacement. No new story work until done.

### 1.2 [P1] Philosophy engine: balanced on paper, illegible in play

`design/WHO_YOU_BECOME.md` / `ROUTES_FOUR.md:54` cite people/sums/land ≈35/36/29% of *random* histories. Real players role-play consistently or pick the obviously kind/efficient option; the doc itself admits the original split was 28/52/6 with land "hardly exists" (`WHO_YOU_BECOME.md:45-46`). Weight-tuning random histories ≠ three equally discoverable psychologies.

- **Axes aren't symmetric agency.** People = intervene; sums = optimise/protect the Plate (default competent play); land = "you decide" deferral — then The Hearths punishes handing decisions back (all three handed back → "only Sigrun stands with you"). If deference-becomes-evasion is the thesis, Acts I–III must teach it before Gate B assigns the route.
- **No feedback before the point of no return.** System is hidden; first naming is Gate B/Ch.12–13. In a 200h game that's assignment, not self-discovery. The old story had diegetic feedback (Ties Page, Gazette, banners, lamp board — `10_CHOICES_ENDINGS.md` §1.4); reboot Beliefs have no equivalent. Add companion arguments about what the player is becoming by Ch.4 and Ch.8, without naming axes.
- **Repeated question, thin coverage** (doc's own words): same people-or-thing question Ch.4/9/10; originally none about a Pokémon; Ch.3/5/7 still decision-less (`WHO_YOU_BECOME.md:45-48,75`). Covering for Reid still saves Frostwick — teaches "lie for friend = objectively better," undercutting axis neutrality. Vex's offers are the standard to copy: "small, tempting, and you meet the person it hurt."

### 1.3 [P1] Route discoverability — Ruin is a trap in both directions

Built rule: hidden total ≥8 by the Veiled Throne, 5 Vex offers ×2 + Reid choices; "never shown… under 8, the choice isn't on screen" (`design/ENDINGS.md:21`); no route without Vex. Refusing early offers on instinct locks you out by Ch.5–11 with no signal — the exact flaw `design/CHOICE_STUDY.md` flags in Reborn's best ending, reproduced larger. Conversely "nothing happens when you do it" reads as "choice didn't matter," encouraging completionist theft. Saving grace: claiming the Plate is explicit and Harlan can always be saved — Ruin is consent, not accident. Keep that. But `ROUTES_FOUR.md` changes the threshold arithmetic again (moths, grudges, ≥2 Vex points) without reconciling built weights. Decide which ships, and consider a post-ending "routes not taken" screen — at 200h/run almost nobody replays blind to find Route III (≥2 optional Mirror Anomalies + belief threshold + follow Ilana).

### 1.4 [P1] Character agency: climax given to other people

`design/CHOICE_STUDY.md` lesson 1: "A route is a person's story. The person walks next to you." The four-route draft instead has them walk *instead of* you:

- **Watch:** Orin fought as Harlan; seven land-stands played as Wardens "without your own team" — doc's own weakest point (`ROUTES_FOUR.md:168`). After 200h building a team, the finale benches it seven times.
- **Hearths:** Orin "beaten by the camp… never fought" (`:214`) — antagonist since Ch.1 removed offstage.
- **Reckoning:** Eighteen before Orin (god, then man) + Solis fires the Crucible "anyway" — player reacts to others' decisions all final chapter.
- **Ruin:** Vex runs. Apt, but every route's companion takes over, leaves, or decides.

Old cast has the opposite problem: small-world destiny (`story/03_CAST.md` — Valen is Ilsa's father/Sigrun's mentor/Kaito's commander; Morwen is Kestrel's mother/PC's saviour; PC is chosen vessel + lost child + everyone's debt; four authored speeches total). Wenlow, "unpreventable Act IV sacrifice / 100-hour heart-plant" (`09_MYSTERIES_FORESHADOWING.md` #10), will read as authorial if the plant is visible — and the doc calls it a plant.

### 1.5 [P1] Ilana has function, not arc

In docs: sweeps Reid 6–0, fights Ch.4/13/17/20, conscience switch gated by ledger count (`ROUTES_FOUR.md:211`), holds stair head (`:214`). A competence wall with a collectible-gated conscience. No interior want, no Antumbra connection, nothing she can be wrong about. If the packet centres her in Route III, the foundation isn't in these docs — she needs scenes wanting something unrelated to Orin/Reid, early enough that Ch.9's Prism Falls choice is about *her*, not a gate check.

### 1.6 [P1] Festival: deterministic but illegible; climax can miss

`design/FESTIVAL_WEB.md`: 75 inputs, 29 people, entrants = "fifteen people you've moved furthest from how they'd usually feel" (`:14`) — love summons as surely as anger. Intended finalist is actually final only **51.0%** of histories (`:184`); Harlan enters only on sums, can appear R16, 0% test-team win rate (`:19,:200`). Friends usually arrive angry (Tessa 71%, Reid 69%, Mila 52%). In-world logic (why fondness/anger = tournament entry? why belief gates Harlan?) is thin: an emotional audit wearing a tournament's clothes. `ROUTES_FOUR.md` says route "never names an opponent" while naming who the final "ought to be" — ought + 51% delivery = half of players get the finale the design calls wrong. Either seed the intended finalist through, or stop calling them the rightful final. Also: Festival Ch.19 + finale Ch.20 + Ch.18 war = three climaxes back-to-back; Festival must be climax *or* false summit, not both. Deed-naming lines are good; keep.

### 1.7 [P2] Pacing & bombshell stacking over 200h

- `design/CHAPTER_BEATS.md` mandates 1–2 key events/chapter, every chapter ● strong; Ch.14 "carries nine beats." When every chapter has a reveal/betrayal/disaster/legendary, none breathes.
- 19 secrets all seeded Act I, payoffs clumped Ch.13–17 (`09_MYSTERIES_FORESHADOWING.md`). Kaito's "80-hour secret": 72 mentions prologue, 0–1 through Ch.3–8 (`STORY_WEAK_SPOTS.md` #5). A secret whose character is absent is storage, not suspense. Orin's 40-year sin surfacing via Celestine's logs in Ch.17 (packet) is the same risk: central truth arriving late as exposition. Route II/Reckoning confessing early is dramatically stronger — steal that timing for the base route via playable evidence, not logs.
- Four-route draft: each route gets one of four world-facts via Giratina's mirror Ch.14. Route-exclusive *interpretation* is good; route-exclusive load-bearing physics (Arceus fading, lender alive) makes other routes' choices uninformed, not different-but-valid. Share the core facts; vary meaning.

### 1.8 [P1] Dialogue: Ch.1 quality does not extrapolate

Sampled `story/50,57,61,68,69,70_REBOOT_SCRIPT_*.md`:

- **Voice convergence.** Ch.1 is distinguishable blind (Edda: "Kelp, tar, and bad decisions"; Tessa: "We're heading to the same town. That's not 'together.'"). By Ch.8–20 everyone speaks aphoristic em-dash thesis lines about lamps/roads/promises/Open Sky. Juno's botanical specificity becomes "Look at us, \PN!" Roman survives because terseness is his voice.
- **Volume.** ~1,648 dialogue-tagged lines across all 21 reboot scripts ≈1–1.5h of main-story reading. Ch.20 finale + final boss + all 3 canon endings = **37 lines**; endings are prose synopses, not scripted scenes. Ruin Ch.17–18 are bullet summaries. Gym leaders get ~2 post-battle lines; Festival opponents ~3 lines each, all conviction speeches — melodrama with no dynamic range, and almost no comedy after Ch.1 (Festival's only light beat: Mina's sign).
- **Contradictions:** `design/DIALOGUE_PASS.md` claims dev text removed from shown lines, yet scripts put map IDs in speech (Kaito: "Ore-Bridge (`635`)"; Ilsa: "Palace of Glass (`347 → 348 → 349`)"). Line-length standards conflict (script ≤105 chars vs pass ≤150; ~1/3 of sampled lines >90 chars, clustering in climaxes). Ruin's best lines are stage directions, which `DIALOGUE_PASS.md` says are never shown — player never reads them unless conveyed visually.
- **Silent PC:** Ruin assigns motive ("You want the throne for yourself!") the player never stated — curiosity/completion players get told who they are. `story/15_COMEDY.md` describes pre-reboot canon (Valen, Team Compost, Kestrel's eels…) and a comedy-third-option system absent from reboot scripts; do not cite it as a current feature.
- **200h accounting:** `design/CONTENT_BY_CHAPTER.md` counts are quota-driven ("one more than the higher of Reborn/Rejuv") and template-heavy (Ch.7: 18 of 19 side puzzles are `box:` variants; Ch.12: 18 of 19 quests are `ER_` errands; 59 quests unreachable on reboot saves sit outside the headline). `design/DENSITY_STANDARD.md` floors trainers/fights/EventMons but **no floor for story scenes/dialogue** — exactly where late chapters are thinnest. 200h is a 100%-completion figure, not story length; market it honestly or players will feel padding before scale.

### 1.9 [P2] Ending logic

Built: menu after last fight; third way gated by 3-of-4 specific early choices, unsignposted (`design/ENDINGS.md`; `ROUTES.md` itself criticises this). Four-route: Reckoning best = clean record + Roman beaten + all 6 ledger entries (3 missable) — completionism, not philosophy; Watch double-counts kindness (route + Zygarde pieces + stands); Hearths guarantees one hearth cold regardless of choice; debt paid in every best ending pre-answers the central moral question (doc flags this for Reuben). The Eighteen: `field="none"` (`design/THE_EIGHTEEN.md:23`) switches off the signature system at the climax; Arceus is judge/victim/indifferent lender depending on route doc; 17 Plates vs 18 plinths/forms needs one clear in-game sentence. Ruin route is fights, not story (~2,000 vs 6,200 words; doc admits it needs ~10,000 more, `design/RUIN_ROUTE.md:44-46,167`) — Renegade comparison fails on scenes/being-seen, the axis players remember. Glass Horizon assumes one post-credits world (`ROUTES_FOUR.md:161` admits breakage) — scope per-route or say so before credits.

**Keep:** Vex offers; throne consent; Festival deed-lines; self-audit docs with counts (`WHO_YOU_BECOME.md`, `STORY_WEAK_SPOTS.md`); quiet beats (Celestine turning her back in Ruin) over boss density. Weak-spots fixes are cameos (one blossom ≠ four chapters of companion absence) — underlying cause is cast size (18 Wardens + 7 crowns + factions + rivals); cut cast or formalise rotation with farewells/returns.

---

## 2. Difficulty / hard-mode feedback

### 2.0 [P0 correction] Hard is built — its late delta is thin

`plugins/Prismfall Core/001_Config.rb:161-176`, `004_Difficulty.rb`: Hard = trainer version `v+100`, forced Set, **no Bag in trainer battles**, AI floor 64. Casual `v+200`, 1.5× EXP. Standard Bag allowed but matched cap on majors (≤ max(2, opponent's count)) — good rule, keep. 1,055 Hard blocks vs 1,064 Standard in `pbs/trainers.txt`, but **87% of Hard variants share identical species + items** with Standard. Late Wardens (Brann G7+) are already 6 mons, IV31, 252 EVs on Standard; sigil boss bars moved to Standard 2026-12-21 (`104_Boss_HardWardens.rb`). Result: **Orin Hard is byte-identical to Standard** (`pbs/trainers.txt:59933`); Harlan/Tessa/Mila/Roman Hard = +1 level only. Standard ate Hard's lunch; Hard = player restrictions + deterministic AI.

Standard is already at/above Rejuv-normal late hardness by own simulator (`design/DIFFICULTY_ALL_ACTS.md`, AI-vs-AI ±9pts): typical teams 0–7% at 17/18 gyms; prepared splits ~70%/coin-flip/<25% (Sigrun 10%, Magnus 20%, Kaito 7%, Eighteen 3–23%). Act I prepared 0% (Dorian, Rook) is a wall before players have tools — Rejuv early gyms are hard but beatable with the road's team. The gap vs Percival/Grief tier is not numbers; it's team-as-machine + attrition.

### 2.1 Teams: doubles are machines, late singles are six individuals

- **Machines:** double gyms. Celestine (`trainers.txt:2106`): Fake Out + Decorate, Mega Mawile, Mimikyu Z + Trick Room, Follow Me/Tailwind Togekiss, Throat Spray Sylveon. Rejuv-tier. Corvin/Odessa/Nyx similar.
- **Sigrun** (`:2250`, cap 90, 90–94, 2 Full Restores): Scarf Flygon + four setup sweepers (Kommo-o/Dragonite/Haxorus/Mega Salamence), no hazards/screens/status/removal on Standard; shared Ice/Fairy/Dragon weakness papered by field (Dragon ×1.5, take ×0.83, Ice ×0.7), not team cover. Hard (`:2298`) is the model: Sash SR Garchomp lead, Specs Dragapult — adds a *role*.
- **Orin** (`:59899`, six Lv100 vs cap 95): five setup sweepers + Milotic; sand chips own Volcarona/Gardevoir; no hazards/screens/pivots. Individually terrifying, collectively incoherent.
- **Harlan** (`:59328`): Guts Conkeldurr leads, Bronzong SR/TR second, rain Kingdra + TR core = two conflicting speed modes AI won't sequence. Two half-teams.
- **Tessa** (`:58865`): Mega Ampharos leads (Mega fires turn 1), Sticky Web second — backwards; Seaking @ Mystic Water. **Mila** (`:58980`): Snow Warning Mega Abomasnow last, so Slush Rush Beartic/QD Frosmoth fight without snow; type-booster items a tier below Wardens. **Roman** (`:59098`) closest to machine (Kingambit ace last, correct) but sand chips own team, no hazards.
- **Eighteen** (`:60930`+): type-cover optimised (best of 2.86M splits), support distributed, but no pivots/removal; same 120-stat chassis ×18. Standard heavily nerfed (HP ×0.5/bar, offense ×0.8; full strength 0/90 prepared). Hard = trained + full offense + restart-from-team-1. Full heal per team, no field.
- **EV/IV split-brain:** Wardens trained on Standard from G7; reboot late bosses (Tessa/Mila/Roman/Harlan/Orin, Eighteen Standard) have no IV/EV lines — engine defaults. Gym 18 Sigrun is more trained than the Lv100 final boss. Normalise before any Hard pass.

### 2.2 Fields, bars, items, AI — systems at/above Rejuv tier

Fields are the strongest suit: 34 fields, transitions ~3 hits, Warden reclaim moves (Sigrun Draco/Clanging reopens Den; Celestine tames back; Magnus restarts Factory). Watch immunity pockets (Glitch/Deep Earth never transform; caverns/Factory ban weather; Den bans hail) removing exact counterplay Rejuv preserves weakened. Playbook admits Odessa Sunny Day→Rainbow never picked by AI in 24 runs — field plays on paper AI won't execute. Boss bars: overflow discarded (excellent anti-burst), status immunity while bars remain, OHKO/Perish = one bar once. Ace always last slot — sometimes wrong mon (Tessa shield on Corviknight, not Mega). Attrition exists only optional/Ruin (Trio Keepers no-heal; Ruin half-heals); Festival full-heals between matches, finale heal-separated — Grief lever unused mainline. Item curve Rejuv-aligned/stingier (`design/ITEM_CURVE.md`); reboot late teams break it (boosters/Sitrus). Boss AI (`010_Bosses_TrainerAI.rb`) beats Rejuv's: top-move (Standard 25% second-best), 1-turn lookahead, Hard adaptive switch prediction, near-exact damage, reads full player movesets (omniscient). Limits: no doubles focus-fire/sequencing, no Mega/Z timing, no setup-denial reasoning, fixed leads, vanilla Bag use. Simulator player rarely switches, so Hard prediction is under-measured — humans will find Hard harder than 43% prepared average.

Doc staleness: `design/BALANCE.md`, `design/TRAINER_FIELD_PLAYBOOK.md`, `THE_EIGHTEEN.md` Casual levels no longer match PBS/plugins. Designing Hard from docs designs for a dead game. PBS+plugins are ground truth; regenerate or banner the docs.

### 2.3 Hard-mode design (concrete)

**Principle: Hard adds new problems, not bigger numbers.** Prepared win rates already 0–30% where it matters; +levels/+bars makes losses less informative. Consider moving some Standard cruelty to Hard (sigil bars G5+, trained EVs G7+) to reopen delta.

1. **Normalise then differentiate reboot late teams.** IV31/252 + real items both modes; Hard role swaps: Mila leads Mega Abomasnow/Aurora Veil; Tessa leads Leavanny, Mega slot 5, Corviknight Defog; Roman Poison Heal Gliscor, Knock Off Weavile, SR Tyranitar; Harlan one speed mode (Bronzong lead TR core; rain as Hard mode-switch or drop); Orin Hard ≠ Standard — Haze Milotic, commit to sand (Excadrill) or remove it.
2. **Second synergy piece on Hard Wardens** (Sigrun Hard is template): missing role, not 7th mon. Magnus Hard removal/screens; Nyx second Fake Out/Intimidate cycle; Celestine Hard keeps Alcremie — currently Hard *removes* her best doubles piece.
3. **Field Hard:** boss starts stage 2; player transition +1 hit; sigil break reclaims field; seed on lead + ace. Attacks player's main counterplay without stats.
4. **Anti-tool slots:** one denial tool per Hard ace (Haze/Encore/Taunt/Knock Off/Unaware); break clears player boosts/screens (generalise Kaito/Ysolde sigils).
5. **AI Hard:** doubles focus-fire + support sequencing; hold Mega/Z for KO/ace; voluntary switch when walled; setup-denial scoring.
6. **Attrition Hard:** Festival SF→Final half-heal; Eighteen half-heal between teams (full-heal+restart is binary: brutal or free). Trio gauntlet is template.
7. **Calibration:** target Hard prepared-AI 25–40% majors, typical ~0%; fix Act I first (Standard prepared 0% leaves Hard nowhere to go). Re-run columns post second-best-pick change, as `DIFFICULTY_ALL_ACTS.md` itself flags. Counter-audit method: for each major, list player's 3 best answers (field flip, setup, specific counter) and verify boss has a *played* response the AI actually selects in sim — not just on the set.

**Specific:** Festival final 3 bars Standard/4 Hard is fine; zero inter-match attrition is the miss. Eighteen needs a field-like system (rotating Plate fields per team) or in-fiction justification for fieldlessness. Finale three fights 5 levels over cap with heals (`ACTS45_DIFFICULTY.md`) is level inflation doing attrition's job — replace with half-heals at cap+2.

---

## 3. Top 10 prioritised actions for agents

1. **Freeze canon bible; banner superseded docs; reconcile packet v8 vs repo routes.** Rationale: §1.1. *Accept:* one doc named source of truth; every other story doc header says CANON or SUPERSEDED→replacement; packet terms (Accord Oversight, Ilana-Antumbra) either designed in repo or removed from packet.
2. **Write Ch.19–20 + endings + Ruin Ch.17–18 as full dialogue scenes.** Rationale: 37-line finale, synopsis endings (§1.8). *Accept:* endings playable as scenes with per-companion beats; no prose-synopsis endings; Ruin ≥ doc's own 10k-word target or scope cut declared.
3. **Diegetic philosophy feedback by Ch.4/Ch.8; make land active.** Rationale: §1.2. *Accept:* blind tester can state their drift before Ch.12; land choices are decisions with cost, not deferrals, or axis renamed.
4. **Ilana arc or demotion.** Rationale: §1.5. *Accept:* ≥2 pre-Ch.9 scenes where Ilana wants something unrelated to Orin/Reid and can be wrong; or packet/route claims removed.
5. **Festival final guarantee or reframe.** Rationale: §1.6. *Accept:* intended finalist reaches final in ≥90% histories, or design/text stops naming an ought-finalist; Harlan cannot be R16 wall.
6. **Normalise late-boss training/items; make Hard teams differ by role.** Rationale: §2.0–2.1. *Accept:* Tessa/Mila/Roman/Harlan/Orin IV31/252 + tier items; zero Hard majors byte-identical/+1-level-only; each Hard major adds ≥1 role (hazard/removal/screens/denial/pivot).
7. **Fix Act I walls; recalibrate.** Rationale: prepared 0% Standard Dorian/Rook. *Accept:* Standard prepared Act I gyms 30–70% in sim; Hard prepared majors 25–40%; columns re-run post-AI-change.
8. **Hard field/AI/attrition package.** Rationale: §2.3 items 3–6. *Accept:* stage-2 start + transition +1 + break-reclaim implemented; Mega/Z hold + setup-denial AI in sim logs; Festival/Eighteen half-heal on Hard.
9. **Dialogue pass 2: voice, comedy, dev-text, line length.** Rationale: §1.8. *Accept:* zero map IDs in spoken lines (grep); one line-length standard enforced; Ch.19 has non-speech light beats; blind voice test: late lines attributable above chance.
10. **Honest content accounting + density floor for story.** Rationale: §1.8. *Accept:* `CONTENT_BY_CHAPTER.md` separates template/errand vs authored, includes Ch.19/20/postgame, unreachable excluded from headline; `DENSITY_STANDARD.md` adds scene/dialogue floor per chapter; "200h" claim labelled completionist or re-measured by playtest.

## 4. Open questions for Reuben

1. Which canon ships: reboot-as-built, four-route draft, or packet v8 (Accord Oversight/Ilana-Antumbra)? Is packet newer than repo?
2. Is debt paid in every best ending intentional? If yes, what is the player's central moral choice?
3. Arceus: judge, victim, or indifferent lender? One answer, all routes.
4. Festival: emotional audit (illegible, 51% intended final) or tournament (seeded, legible)? Which fantasy wins?
5. Hard identity: player restrictions (Set/no Bag) + team surgery, or also moving Standard cruelty (bars/trained EVs) up to Hard? How hard should Standard Act I be?
6. 200h: completionist figure acceptable to market, or cut template content and claim story hours honestly?
7. Ruin motive: keep assigning throne-hunger to silent PC, or rewrite to motive-agnostic recoil?
8. Glass Horizon: per-route post-game states, or scoped to one ending family — and told to player when?
