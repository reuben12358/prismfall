# Reboot Script — THE SINGULAR RUIN ROUTE FINALE: "The Hollow Jewel" (Ch 17–20 Divergence)

> **Canonical Lock:** Story Reboot Rev 2.1 (`PROPOSAL.md` §8, §12.1, §12.6).
> **Active Trigger:** Strictly when `pf_chose?(:ch12_ruin_ponr, :ruin)` (seized the Mind Plate at Lucent's Palace of Glass in Chapter 12).
> **Structural Law:** You keep all 18 badges (level caps & obedience remain intact), the built Ruin Route infrastructure (`maps 960–979`, `story_ruin.py`, `038_RuinGauntlets.rb`) stays active, and **every former rival, Warden, Champion Harlan, AND Director Orin Vey unite as the desperate heroes trying to stop YOU!**
> **Animated Stage Tableau Hooks:** `pf_stage_ch18_reshiram` (Wyrmscar breach) & `pf_stage_ch20_prism_finale` (Eclipse Prism Arena)!

---

## Chapters 17–18 (Ruin Divergence — Gloaming `440` & Wyrmrest `460/865`)
- **Ch 17 (Gloaming `440`):** Celestine refuses to speak a single polite word; after Gym 17, Ilana tries to intercept you with a desperate warning (*"Orin wanted to mend Velmora—you're just hollowing it out!"*), falls (`Lv 87–90`), and you seize the **Pixie Plate** from beneath the Great Tree.
- **Ch 18 (Wyrmrest `460` & Wyrmscar Depths `865`):** Sigrun battles you in grim silence (`Gym 18`), then tries to bar Wyrmscar Depths (`865`). You wake and subdue **Reshiram** (`pf_stage_ch18_reshiram`, `Lv 90`) by force, claim the final **Draco Plate**, and ignore the burning Glass Dunes below as you march straight up the Pilgrim Pass with all 17 Plates!

---

## Chapter 19–20 (Ruin Finale — Eclipse Skies over Crownhaven `880 → 893 → 495 → 491`)
*(No Festival. No cheering crowd. Every street in Lower Crownhaven `480` is shuttered under bruised violet-black eclipse skies.)*

### 1. The Pilgrim Pass (`Map 880` → `893 [49, 53]`): The Last Alliance of Wardens
```
(Standing shoulder-to-shoulder beneath the Eighteen Gates Arch are three people who never agreed on anything until YOU: COMMANDER HOLLIS, CAPTAIN ASTRID, and WARDEN JUNO!)
[portrait: HOLLIS, serious]
[name: Commander Hollis] I spent ten years fighting Isenmar's shields—and today I'm honored to stand beside Captain Astrid against you, \PN.
[portrait: ASTRID, angry]
[name: Captain Astrid] You stole seventeen kingdoms' lifeblood and didn't even blink at the refugees on the dunes!
[portrait: JUNO, sad]
[name: Juno] ...Please, \PN. For the kid who stepped off the ferry in Ferrow's Landing—stop right here!

RUIN GAUNTLET 1 (`038_RuinGauntlets.rb`):
  - Battle 1A: [:COMMANDER_HOLLIS, "Hollis", 4] + [:CAPTAIN_ASTRID, "Astrid", 2] (Tag · Lv 93–96)
  - Battle 1B: [:RIVAL_JUNO, "Juno", 8] (Solo 6 mons · Lv 95–96)

[portrait: HOLLIS, deadpan]
[name: Commander Hollis] ...Gods help Crownhaven.
(You step through the Eighteen Gates alone.)
```

### 2. Basilica Steps (`Map 495` Processional Plaza `[25, 13]`): Champion Harlan & Zygarde Complete
```
(Champion Harlan stands alone at the top of the marble steps—Zygarde Complete Forme towering defensively in emerald-gold behind him.)
[portrait: HARLAN, angry]
[name: Champion Harlan] I saved your life on my watch in Lumen, kid—and watched you throw every friend you had into the fire for power!
[portrait: HARLAN, serious]
[name: Champion Harlan] Zygarde is the Guardian of Order. Neither of us is letting you cross that threshold!

BATTLE: [:CHAMPION_HARLAN, "Harlan", 2] — Field: :PRISM_ARENA · 6 mons at Lv 98–100 (Zygarde Complete 100 · 2 bars; canLose = false)

[portrait: HARLAN, sad]
[name: Champion Harlan] ...Zygarde... forgive me...
(The Grand Portal `[25, 13]` swings open onto the silent, empty Prism Arena.)
```

### 3. The Silent Prism Arena (`Map 491` Altar Stage): The Desperate Alliance (Orin + Reid + Tessa + Mila + Roman)
```
(Inside the empty amphitheater beneath the eclipse sky, five figures stand before the Crucible plinth—**DIRECTOR ORIN VEY** standing side-by-side with **REID, TESSA, MILA, and ROMAN**!)
[portrait: ORIN, serious]
[name: Director Orin] Funny how history rhymes, \PN. All five of us spent a year at each other's throats...
[portrait: ORIN, angry]
[name: Director Orin] ...until you showed us what a real tyrant looks like.
[portrait: REID, sad]
[name: Reid] I gave up everything chasing your shadow—and I'd still rather lose beside them than win like you!
[portrait: TESSA, angry]
[name: Tessa] You aren't touching the Jewel!
[portrait: MILA, serious]
[name: Mila] Not while any of us can still stand!
[portrait: ROMAN, angry]
[name: Roman] Shut up and battle, \PN! Let's finish this!

RUIN FINALE GAUNTLET (`038_RuinGauntlets.rb` · auto-heals optional/per harness contract):
  - Fight 1 (Tag): [:RIVAL_TESSA, "Tessa", 4] + [:RIVAL_MILA, "Mila", 4] (Lv 96–98)
  - Fight 2 (Tag): [:RIVAL_REID, "Reid", 6] + [:RIVAL_ROMAN, "Roman", 6] (Lv 97–99)
  - Fight 3 (Final Human Stand): [:DIRECTOR_ORIN, "Director Orin", 2] (6 mons at Lv 100, Mega Gardevoir; Field: :PRISM_ARENA)

[portrait: ORIN, sad]
[name: Director Orin] ...You won. Look around the stands, Champion. Not a single cheer.
```

### 4. Silencing Arceus & The Empty Plinth Ending
```
(SHOW ANIMATED STAGE TABLEAU: `Prismfall::StageTableau.show("pf_stage_ch20_prism_finale")` → `hold(2.6)` → `hide`.)
(All seventeen stolen Plates lock forcefully into the Hollow Jewel Crucible—forcing ARCEUS down under eclipse skies!)
BATTLE: [:BOSS_ARCEUS_HOLLOW, "Arceus"] — 17-Plate Eclipse Climax · Lv 100 · `:catch => false` · Field: :PRISM_ARENA

(Arceus's radiant wheel dims to silent white stone. The wind dies completely across Crownhaven.)
(Cut to the Coronation Plinth: you sit alone on the stone throne beneath a motionless, cloudless sky. No rivals. No music—only distant wind over empty marble.)
(SHOW ENDING CARD: `"RUIN ENDING — THE HOLLOW JEWEL"` → Postgame opens with Ruin world-state flag `:ruin_ending_clear`.)
```
