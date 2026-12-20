# Reboot Script — Chapter 15: "The Iron Crucible" (Cogsworth → Roman POV → Zekrom)

> **Canonical Lock:** Story Reboot Rev 2.1 (`PROPOSAL.md` §7, §12.1–12.3, §12.6, §12.8–12.9).
> **Chapter State:** `V101 STORY_ACT = 4`, `V102 STORY_CHAPTER = 15`, `V164 RB_CH15_STEP`, `Cap = 82` (Magnus · Gym 15 · Steel).
> **Computed Branch (`:ch15_roman_deal`):** `:clean` iff `Prismfall::Tallies.roman_clean?` AND player beats Roman here; otherwise `:backs_orin` (triggers Hollis + Magnus 3+3 tag battle before Gym 15!).
> **Playable POV #4:** **ROMAN (`Loadout 9`, Lv 79 · 6 mons · Bag `{HYPERPOTION: 3, MAXPOTION: 1, REVIVE: 2}`)** inside Strade Works Foundry (`403–405`)!
> **Animated Stage Tableau Hook:** `Prismfall::StageTableau.show("pf_stage_ch15_zekrom")` at Scene 15.3!
> **Exact Built Route:** `801` Slag Mesa → `811` Smokestack Parade → `400` Cogsworth → `403/405` Strade Works → `413` Cogsworth Gym.

---

## Map 400 — Cogsworth (Foundry Floor `[67, 33]` · Gym Citadel `[44, 17]`)

### EV "RB Roman's Crucible Clash" (Touch `[64..67, 36]` outside Strade Works · `RB_CH15_STEP == 0` → `1` · Scene 15.1)
```
--- IF CANON (`:ch12_ruin_ponr != :ruin`) ---
(Commander Hollis's iron barricades ring Strade Works while furnace-steam roars behind the soot-black glass.)
(Roman steps down from the gantry with arms folded, sharp-eyed and coiled like a steel spring.)
[portrait: ROMAN, serious]
[name: Roman] Look who finally crawled out of Antumbra's fog. Thought Ysolde's ghosts might've slowed you down.
[name: Roman] Magnus let Dr. Solis bolt Orin's Crucible core straight onto Cogsworth's Iron Plate inside.
[portrait: ROMAN, smug]
[name: Roman] Don't look shocked—Magnus doesn't love Crownhaven. He just loves furnaces that don't starve for a century.
[portrait: ROMAN, neutral]
[name: Roman] And Director Orin just invited me up to the Drafting Vault with a shiny brass chair and a neat pitch.
[portrait: ROMAN, serious]
[name: Roman] Before I walk in there and give him my answer, I want one honest metric—not Tessa's notes or Reid's guilt.
[name: Roman] Show me what you're actually fighting for, \PN. No speeches. Full six-on-six right here on the iron!

BATTLE: [:RIVAL_ROMAN, "Roman", 3] — Field: :FACTORY · 6 mons at Lv 81–84 (Weavile 81, Electivire 81, Gliscor 82, Drapion 82, Magmortar 83, Kingambit 84; canLose = true)

--- IF WIN ---
[portrait: ROMAN, deadpan]
[name: Roman] ...Huh. Not a single wasted turn. Fine—you actually mean every word of it.
[portrait: ROMAN, smug]
[name: Roman] Wait outside the gate, \PN. I've got an appointment upstairs to ruin.
--- IF LOSE ---
[portrait: ROMAN, smug]
[name: Roman] All conviction, half a tempo too slow. That's what I thought—stay behind the barricades.
--- END ---

(Compute `:ch15_roman_deal` -> Fade straight into **PLAYABLE POV #4: ROMAN (`Loadout 9`)** inside `Map 405` Drafting Vault!)

--- IF RUIN ROUTE (`:ch12_ruin_ponr == :ruin`) ---
(Commander Hollis and Roman block the Strade Works gantry shoulder-to-shoulder—united against you!)
[portrait: HOLLIS, angry]
[name: Commander Hollis] Cogsworth is sealed against you, \PN. You aren't tearing another Plate out of Velmora!
[portrait: ROMAN, angry]
[name: Roman] Never thought I'd share a barricade with a Mandate brass-hat...
[portrait: ROMAN, deadpan]
[name: Roman] Congratulations, \PN. You actually managed to make Hollis the reasonable option!

BATTLE: Tag [:COMMANDER_HOLLIS, "Hollis", 2] + [:RIVAL_ROMAN, "Roman", 4] — Field: :FACTORY · 3 + 3 mons at Lv 81–84 (canLose = false)
[portrait: HOLLIS, angry]
[name: Commander Hollis] Tch—barricade's breached! Alert the Foundry Floor!
(You force your way past both downed teams straight into Strade Works `403`!)
--- END ---
```

---

## Map 405 — Strade Works - Drafting Vault (Playable POV #4 — ROMAN · `Loadout 9` · Scene 15.2)

### EV "RB Roman POV — Solis's Overdrive Blueprint & Orin's Offer" (`RB_CH15_STEP == 1` → `2`)
```
(Title Banner: "SIDE STORY — STRADE WORKS FOUNDRY · ROMAN". Optional Magnus talk: "Touch my calipers without asking, boy, and I'll weld your boots down. These are my relays—speak plainly.")
(Inside the oil-scented Drafting Vault, Roman pulls back a canvas tarp over Dr. Solis's red-ink Crucible annex.)
[portrait: ROMAN, shocked]
[name: Roman] ...Hold on. Page four isn't a load-balancer at all!
[name: Roman] This secondary bypass vents lethal thermal overload straight into Cogsworth's lower foundry wards!
(Quiet footsteps echo from the upper catwalk as Director Orin steps out of the iron shadow.)
[portrait: ORIN, neutral]
[name: Director Orin] Acceptable thermal margin, Roman. The lower blocks clear in twenty minutes.
[name: Director Orin] Once the Bound Jewel locks, no Velmoran furnace will ever starve through winter again.
[portrait: ORIN, serious]
[name: Director Orin] Harlan failed the test in Lucent because he mistook sentiment for stewardship. Velmora needs spine, not apologies.
[portrait: ORIN, happy]
[name: Director Orin] You have clarity and zero illusions. Stand with the Mandate, and the Champion's seat is yours before the Equinox.

--- IF CANON & `:ch15_roman_deal == :clean` (Never lied in Ch 8, never let Fist Plate cross, AND beat Roman cleanly!) ---
(Roman studies the red-ink annex for one silent beat—then snaps the binder shut.)
[portrait: ROMAN, deadpan]
[name: Roman] ...Pass.
[portrait: ORIN, shocked]
[name: Director Orin] Excuse me?
[portrait: ROMAN, smug]
[name: Roman] You heard me. If I want the Champion's chair, I'll take it on the bracket—not after you clear \PN out of my lane.
[portrait: ROMAN, serious]
[name: Roman] And more than that—I despise sloppy math. Anyone writing off three housing blocks as 'thermal margin' is a hack.
(Roman slides the steel-clipped folder across the table straight to Warden Magnus in the doorway.)
[portrait: ROMAN, serious]
[name: Roman] Read page four, Magnus. Your shiny new partner wired your own city to fry.
[portrait: MAGNUS, angry]
[name: Magnus] ...Well, well. Dr. Solis swore up and down she only touched the main busbar.
[portrait: MAGNUS, deadpan]
[name: Magnus] Never trust a shiny theorist with a soldering iron. You call this 'stabilizing' my wards, Director?
[portrait: ORIN, neutral]
[name: Director Orin] Careful, Warden. Strade Works already signed the Mandate charter.
[portrait: MAGNUS, smug]
[name: Magnus] And *my* hands poured every conduit under this floor, Director. I know these relays blindfolded.
[name: Magnus] Good luck guessing which secondary breaker I 'accidentally' cross-wire when the real test comes.
[portrait: MAGNUS, serious]
[name: Magnus] Thank you, boy. Keep walking straight—you've got sharper eyes than half my foremen.
(UNLOCKS MAGNUS'S CH 20 CRUCIBLE SABOTAGE PAYOFF!)

--- ELSE IF CANON (`:ch15_roman_deal == :backs_orin`) ---
(Roman's jaw tightens as he stares down at the red-ink schematics, closing the folder slowly.)
[portrait: ROMAN, serious]
[name: Roman] I watched \PN bend the rules on that bridge the second it got personal. Everyone preaches clean hands till it hurts.
[portrait: ROMAN, deadpan]
[name: Roman] If nobody else on this circuit has the spine to finish the job, fine. Evacuate those blocks—and I'll take the seat.
[portrait: ORIN, happy]
[name: Director Orin] A refreshing lack of theatrics. Commander Hollis will keep the Foundry Floor clear of interruptions.
[portrait: MAGNUS, serious]
[name: Magnus] ...Hmph. Don't mistake my silence for applause, Director. Just keep my turbines standing.
(Back in Player control on Foundry Floor `403`: you must fight **Hollis + Magnus Tag Battle** `[3 + 3 at Lv 81–84]` first!)
--- END ---
```

---

## Map 403 — Strade Works - Foundry Floor (Scene 15.3 · Tag Battle & Zekrom Awakens)

### EV "RB Zekrom Awakens Over the Crucible" (`RB_CH15_STEP == 2` → `3`)
```
--- IF CANON & `:ch15_roman_deal == :backs_orin` (Before Zekrom) ---
[portrait: HOLLIS, serious]
[name: Commander Hollis] Orders from the Director, \PN. The Foundry Floor is sealed until Solis completes the Crucible test-fire.
[portrait: MAGNUS, serious]
[name: Magnus] Roman made his call, kid, and my foundries keep ten thousand Cogsworth families fed.
[portrait: MAGNUS, angry]
[name: Magnus] I won't let some touring challenger wreck my grid on a hunch. Step off my steel—or prove you can break it!
BATTLE: Tag [:COMMANDER_HOLLIS, "Hollis", 2] + [:LEADER_MAGNUS, "Magnus", 50] — Field: :FACTORY (canLose = false)
[portrait: MAGNUS, deadpan]
[name: Magnus] ...Hmph. Built like an anvil, aren't you? Fine—go see what Solis actually bolted under my roof.

--- IF RUIN ROUTE ---
(High on the iron catwalk, Roman watches in grim disgust as you tear the Iron Plate straight out of the Crucible frame.)
[portrait: ROMAN, serious]
[name: Roman] ...Look at what you turned into. Not a Champion—just a louder Orin.
[portrait: ROMAN, angry]
[name: Roman] Fine. I'm done waiting on miracles. Tell Reid and the others I'm meeting them in Underveil.
--- END ---

(SE: Thunder1 — Every transformer in Strade Works screams—cobalt arcs whipping across the rafters as the Iron Plate shears loose!)
(SHOW ANIMATED STAGE TABLEAU: `Prismfall::StageTableau.show("pf_stage_ch15_zekrom", 2.6)`.)
(Glass shatters overhead! ZEKROM crashes into the storm-lit foundry, cobalt tail-turbine roaring over the furnaces!)
(HIDE STAGE TABLEAU: `Prismfall::StageTableau.hide`.)
--- IF CANON ---
[portrait: SOLIS, shocked]
[name: Dr. Solis] Magnificent—no, the voltage spike is off the chart! The Iron Plate core is resonating with the Dragon of Ideals!
[portrait: SOLIS, panic]
[name: Dr. Solis] Someone ground that arc before it melts the entire Crucible housing—NOW!
--- END ---

BATTLE: [:BOSS_ZEKROM, "Zekrom"] — 3 bars · Lv 84 · `:catch => false` · `:ZEKROM_ENGINE`

(With a thunderclap rattling every rivet in Cogsworth, Zekrom blasts up through the broken skylight into the storm!)
(On Canon: Through the ozone haze, Dr. Solis snatches the cooling Iron Plate into a lead case and bolts for the freight lift; Magnus leans on a bent girder, grim-faced and waiting—Cogsworth Gym 15 `413` opens!)
(On Ruin: You pry the white-hot Iron Plate free of the scorched cradle and drop it into your pack.)
(Cogsworth Gym 15 `413` — Magnus live team: Ferrothorn 80, Excadrill 81, Kingambit 82, Klinklang 83, Scizor 83, Metagross 85; TM91 Flash Cannon + Badge 15!)
(SET `RB_CH15_STEP = 3`, Gym badge hook -> `4` & `V102 STORY_CHAPTER = 16`. The Brink `832` → Hanging Stair `820` → Drownings `821` → Underveil `420` open!)
```
