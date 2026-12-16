# Reboot Script — Chapter 9: "The Siege of Verdance" (The Root Road → Verdance)

> **Canonical Lock:** Story Reboot Rev 2.1 (`PROPOSAL.md` §6, §12.1–12.2, §12.8).
> **Chapter State:** `V101 STORY_ACT = 3`, `V102 STORY_CHAPTER = 9`, `V158 RB_CH9_STEP`, `Cap = 59` (Juno · Gym 9 · Grass).
> **Choice Key:** `:ch9_siege` (`:vault` = Meadow Plate SAVED, Verdance gates damaged / `:gates` = city spared, Meadow Plate LOST to Hollis).
> **Note:** Per §12.2, the **Insect Plate** (Briarwick) is confiscated off-screen under Crownhaven's Emergency Containment Mandate at the start of Act III (`Plates Lost` advances by 1).
> **Exact Built Route:** `692` Tailings → `680` Rootdeep → `681` Prism Falls → `693` Briarway → `280` Verdance → `293` Verdance Gym.

---

## Map 680 — The Rootdeep (North Trail `[32..35, 0]` · Ancient Vault Clearing `[34, 24]`)

### EV "RB Mandate Proclamation & Arcade Rotom Call" (Autorun on arrival · `RB_CH9_STEP == 0` → `1` · Scene 9.1)
```
(SE: phone_ring — Your Pokégear buzzes with a crackling neon jingle; Rook's Arcade Rotom pops onto the screen!)
[portrait: ROOK, serious]
[name: Rook] \PN—keep moving! Orin just pushed an Emergency Containment Mandate through the Festival Council!
[portrait: ROOK, angry]
[name: Rook] Directorate troops walked straight into Briarwick this morning and boxed up Tamsin's Insect Plate!
[name: Rook] Commander Hollis is already marching into Verdance for the Meadow Plate—and Roman's riding flank!
[portrait: ROOK, happy]
[name: Rook] Oh—and I beamed the Rotom Catalog over your signal! My Arcade buddy wants to help out!
(RECEIVE KEY ITEM: `:ROTOMCATALOG`.)
[portrait: TESSA, serious]
[name: Tessa] Briarwick's Insect Plate is gone... and Juno's holding Verdance right now! Let's run!
(SET `RB_CH9_STEP = 1`.)
```

---

## Map 280 — Verdance - Market Terraces (Bridge Warden `[45, 48]` · Gate Serjeant `[73, 11]` · Cathedral `[16, 25]`)

### EV "RB Two-Front Siege Choice" (Touch `[44..47, 50]` · `RB_CH9_STEP == 1` → `2` · Scene 9.2 · Action & Consequence)
```
(Verdance's bells clang across the terraces. Juno sprints onto the central bridge at [45, 48] beside her Tsareena.)
[portrait: JUNO, angry]
[name: Juno] \PN! Hollis split his column—HE'S pushing into the Rootdeep vault for our Meadow Plate!
[portrait: JUNO, panic]
[name: Juno] And Roman's leading the Directorate vanguard right against the east Market Gates at [73, 11]!
[portrait: JUNO, serious]
[name: Juno] I can hold one front, you take the other—which one are you holding?!
(If Plates Lost Ledger == 7, display `WARNING: Letting Hollis take the Meadow Plate will give Orin 8 Plates and trigger Premature Crucible Ignition at the end of Act IV!`)

> Hold the Rootdeep Vault against Commander Hollis (`:vault` · Meadow Plate SAVED · Verdance gates take damage)
> Hold the Market Gates against Roman (`:gates` · Verdance spared · Hollis takes the Meadow Plate)

--- IF :vault ---
(You rush south back to Rootdeep `[34, 24]` where Commander Hollis stands before the mossy Meadow Plate vault.)
[portrait: HOLLIS, neutral]
[name: Commander Hollis] Stand aside, \PN. Under Emergency Mandate Four, this Plate transfers to Crownhaven custody.
[portrait: HOLLIS, serious]
[name: Commander Hollis] ...Very well. Show me what eight badges look like.

BATTLE: [:COMMANDER_HOLLIS, "Hollis", 1] — Field: :FOREST · 6 mons at Lv 57–60 (Braviary 57, Arcanine 57, Magnezone 58, Empoleon 58, Aggron 59, Metagross 60; canLose = false)

[portrait: HOLLIS, deadpan]
[name: Commander Hollis] Impressive discipline. Mandate units—withdraw from the vault. We do not waste lives on a stalemate.
(Hollis salutes crisply and withdraws. Juno arrives breathless—smoke rises faintly from the east gate.)
[portrait: JUNO, sad]
[name: Juno] The east gate stonework took a beating from Roman's squad, \PN... but the Meadow Plate is SAFE!

--- IF :gates ---
(You sprint to Market Gates `[73, 11]` where Roman waits in front of Mandate lines.)
[portrait: ROMAN, smug]
[name: Roman] Look who chose the crowd over the stone. Fine by me—let's see if you learned anything since Duneholt!

BATTLE: [:RIVAL_ROMAN, "Roman", 2] — Field: :CITY · 6 mons at Lv 58–60 (Weavile 58, Electivire 58, Gliscor 59, Drapion 59, Magmortar 59, Bisharp 60; canLose = false)

[portrait: ROMAN, angry]
[name: Roman] Tch! Fine—the gate's yours! Hold your breath and look toward the Rootdeep!
(Distant horn sounds from the Rootdeep—a Directorate cargo skiff lifts through the canopy carrying the Meadow Plate.)
[portrait: JUNO, sad]
[name: Juno] Not a single civilian hurt at the gates, \PN... but Hollis got past me to the Meadow Plate.
--- END ---

[portrait: JUNO, serious]
[name: Juno] Either way, I'm Verdance's Warden now. Meet me inside Verdance Gym (`293`)—earn Badge Nine cleanly!
(SET `RB_CH9_STEP = 2`. Verdance Gym 9 opens.)
```

---

## Map 293 — Verdance Gym (Gym 9 · Grass · Cap 59 · Warden Juno)
```
(Live Gym 9 battle stands: Whimsicott 57, Florges 57, Lilligant 58, Shiinotic 59, Roserade 59, Tsareena 61; TM53 Energy Ball + Badge 9.)
[portrait: JUNO, happy]
[name: Juno] You fought like the wind through the canopy! Take Badge Nine—you've outgrown every lesson I ever gave you!
[portrait: JUNO, serious]
[name: Juno] Word from the north: Hollis's columns are already massing on Whalebone Road outside Rimeholt.
[name: Juno] Take the Hart Road (`700 → 701 → 712`) north—Anja and Mila are going to need you!
(SET `RB_CH9_STEP = 3`, `V102 STORY_CHAPTER = 10`.)
```
