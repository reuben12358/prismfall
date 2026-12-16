# Reboot Script — Chapter 15: "The Iron Crucible" (Cogsworth → Roman POV → Zekrom)

> **Canonical Lock:** Story Reboot Rev 2.1 (`PROPOSAL.md` §7, §12.1–12.3, §12.6, §12.8–12.9).
> **Chapter State:** `V101 STORY_ACT = 4`, `V102 STORY_CHAPTER = 15`, `V164 RB_CH15_STEP`, `Cap = 82` (Magnus · Gym 15 · Steel).
> **Computed Branch (`:ch15_roman_deal`):** `:clean` iff `:ch8_reids_bridge != :cover` AND `:ch8_reids_bridge != :let_cross` AND player beats Roman here; otherwise `:backs_orin` (triggers Hollis + Magnus 3+3 tag battle before Gym 15!).
> **Playable POV #4:** **ROMAN (`Loadout 9`, Lv 79 · 6 mons · Bag `{HYPERPOTION: 3, MAXPOTION: 1, REVIVE: 2}`)** inside Strade Works Foundry (`403–405`)!
> **Animated Stage Tableau Hook:** `Prismfall::StageTableau.show("pf_stage_ch15_zekrom")` at Scene 15.3!
> **Exact Built Route:** `801` Slag Mesa → `811` Smokestack Parade → `400` Cogsworth → `403/405` Strade Works → `413` Cogsworth Gym.

---

## Map 400 — Cogsworth (Foundry Floor `[67, 33]` · Gym Citadel `[44, 17]`)

### EV "RB Roman's Crucible Clash" (Touch `[64..67, 35]` outside Strade Works · `RB_CH15_STEP == 0` → `1` · Scene 15.1)
```
--- IF CANON (`:ch12_ruin_ponr != :ruin`) ---
(Commander Hollis's iron barricades ring Strade Works while Roman steps out from the gantry, arms crossed.)
[portrait: ROMAN, serious]
[name: Roman] Look who crawled out of Antumbra. Magnus let Dr. Solis anchor Orin's Crucible core to Cogsworth's Iron Plate inside.
[portrait: ROMAN, smug]
[name: Roman] Magnus figures a working Crucible keeps his foundries running for a century. And Orin just made me an offer I'm weighing.
[portrait: ROMAN, serious]
[name: Roman] Show me what you're actually fighting for, \PN. No speeches. Full six-on-six right here!

BATTLE: [:RIVAL_ROMAN, "Roman", 3] — Field: :FACTORY · 6 mons at Lv 81–84 (Weavile 81, Electivire 81, Gliscor 82, Drapion 82, Magmortar 83, Kingambit 84; canLose = true)

(Fade straight into **PLAYABLE POV #4: ROMAN (`Loadout 9`)** inside `Map 403/405` Strade Works!)

--- IF RUIN ROUTE (`:ch12_ruin_ponr == :ruin`) ---
(Commander Hollis AND Roman block Strade Works together—side by side against YOU!)
[portrait: HOLLIS, angry]
[name: Commander Hollis] Cogsworth is sealed against you, \PN. You aren't tearing another Plate out of Velmora!
[portrait: ROMAN, angry]
[name: Roman] Never thought I'd stand next to a Mandate officer... but you left me no choice!

BATTLE: Tag [:COMMANDER_HOLLIS, "Hollis", 2] + [:RIVAL_ROMAN, "Roman", 4] — 3 + 3 mons at Lv 81–84 (canLose = false)
(You force your way into Strade Works `403` and rip the Iron Plate loose yourself!)
--- END ---
```

---

## Map 403 / 405 — Strade Works (Playable POV #4 — ROMAN · `Loadout 9` · Scene 15.2)

### EV "RB Roman POV — Solis's Overdrive Blueprint & Orin's Offer" (`RB_CH15_STEP == 1` → `2`)
```
(Title Banner: "SIDE STORY — ROMAN · STRADE WORKS FOUNDRY". Player controls ROMAN walking `403 → 405` Drafting Vault.)
(In the Drafting Vault `405 [12, 6]`, Roman discovers Dr. Solis's concealed red-ink schematic wired into Magnus's Crucible relays!)
[portrait: ROMAN, shocked]
[name: Roman] ...Wait. This secondary bypass isn't stabilizing Cogsworth—it vents lethal overload straight into the lower foundry wards!
(Director Orin Vey steps quietly out of the upper shadow.)
[portrait: ORIN, neutral]
[name: Director Orin] Acceptable thermal margin, Roman. The wards can be evacuated in twenty minutes—once the Jewel is bound, nobody freezes again.
[portrait: ORIN, happy]
[name: Director Orin] Harlan failed the test in Lucent. Velmora needs a Champion with backbone, not sentiment. Stand with me, and the seat is yours.

--- IF CANON & `:ch15_roman_deal == :clean` (Never lied in Ch 8, never let Fist Plate cross, AND beat Roman cleanly!) ---
[portrait: ROMAN, deadpan]
[name: Roman] ...Pass.
[portrait: ORIN, shocked]
[name: Director Orin] Excuse me?
[portrait: ROMAN, smug]
[name: Roman] You heard me. I don't want a throne handed over on rigged blueprints—and I don't need you clearing \PN out of my bracket.
[portrait: ROMAN, serious]
[name: Roman] (turning to Warden Magnus in the doorway) Look at page four, Magnus. Your "partner" wired your own city to fry.
[portrait: MAGNUS, angry]
[name: Magnus] ...So she did. Thank you, boy. I'll handle the secondary relays myself when the time comes.
(UNLOCKS MAGNUS'S CH 20 CRUCIBLE SABOTAGE PAYOFF!)

--- ELSE IF CANON (`:ch15_roman_deal == :backs_orin`) ---
[portrait: ROMAN, serious]
[name: Roman] \PN cut corners on that bridge when it got hard. If nobody else has the spine to finish this, I'll take the seat.
(Back in Player control: You must fight **Hollis + Magnus Tag Battle** `[3 + 3 at Lv 81–84]` on the Foundry Floor `403` before Gym 15 opens!)

--- ELSE IF RUIN ROUTE ---
(Roman watches from the catwalk as YOU rip the Iron Plate straight out of the Crucible frame.)
[portrait: ROMAN, serious]
[name: Roman] ...Look at what you turned into. Fine. Tell Reid and the others I'm meeting them in Underveil.
--- END ---
```

---

## Map 403 — Strade Works - Foundry Floor (Scene 15.3 · Zekrom Awakens)

### EV "RB Zekrom Awakens Over the Crucible" (`RB_CH15_STEP == 2` → `3`)
```
(SE: Anim/Thunder — Cobalt lightning arcs violently through the vaulted iron rafters as Solis's test-fire tears loose the Iron Plate's lock!)
(SHOW ANIMATED STAGE TABLEAU: `Prismfall::StageTableau.show("pf_stage_ch15_zekrom")` → `hold(2.6)`.)
(ZEKROM roars across the storm-lit skylight, cobalt tail-turbine igniting the foundry!)
[portrait: SOLIS, shocked]
[name: Dr. Solis] The Iron Plate core is resonating with the Dragon of Ideals! Contain the arc—NOW!
(HIDE STAGE TABLEAU: `Prismfall::StageTableau.hide`.)

BATTLE: [:BOSS_ZEKROM, "Zekrom"] — 3 bars · Lv 84 · `:catch => false` · Field: :FACTORY / :NEON_GRID

(Zekrom bursts upward through the shattered glass roof into the storm sky; Solis escapes with the Iron Plate on Canon, while you pocket it on Ruin.)
(Cogsworth Gym 15 `413` opens — Magnus live team: Ferrothorn 80, Excadrill 81, Kingambit 82, Klinklang 83, Scizor 83, Metagross 85; TM91 Flash Cannon + Badge 15!)
(SET `RB_CH15_STEP = 3`, `V102 STORY_CHAPTER = 16`. The Brink `832` → Hanging Stair `820` → Drownings `821` → Underveil `420` open!)
```
