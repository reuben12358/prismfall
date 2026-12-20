# Reboot Script — THE SINGULAR RUIN ROUTE FINALE: "The Hollow Jewel" (Ch 17–20 Divergence)

> **Canonical Lock:** Story Reboot Rev 2.1 (`PROPOSAL.md` §8, §12.1, §12.6; `design/THE_EIGHTEEN.md`).
> **Active Trigger:** Strictly when `Prismfall::Tallies.ruin?` (seized the Mind Plate at Lucent's Palace of Glass in Chapter 12).
> **Structural Law:** You keep all 18 badges (level caps & obedience remain intact), and **every former rival, Warden, Champion Harlan, AND Director Orin Vey unite as the desperate heroes trying to stop YOU!**
> **Animated Stage Tableau Hooks:** `pf_stage_ch18_reshiram` (Wyrmscar breach) & `pf_stage_ch20_prism_finale` (Eclipse Prism Arena)!

---

## Chapters 17–18 (Ruin Divergence — Gloaming `440` & Wyrmscar Depths `865`)
- **Ch 17 (Gloaming `440`):** The luminous petals stop drifting as you step beneath the Great Tree. Celestine looks once at the stolen Plates humming cold on your belt—no fairytale wit, no welcome—closes her eyes in sorrow, and turns her back without a word. After Gym 17, Ilana drops onto the Cloister steps on her own conscience (*"Orin at least wanted to mend Velmora—you're just hollowing it out piece by piece!"*), falls (`[:FIXER_ILANA, "Ilana", 3]`, `:FAIRY_TALE`), and you tear the **Pixie Plate** from beneath the Great Tree's roots.
- **Ch 18 (Wyrmscar Depths `865`):** Sigrun bars the White-Flame altar in iron silence (*"Sixteen stolen Plates wasn't enough for you. Even a dragon knows when a hunter has lost their soul."*). The canyon ignites, forcing her back as **Reshiram** (`pf_stage_ch18_reshiram`, `:RESHIRAM_WYRMREST`) turns its scorching fire squarely on you. You shatter its flame, pry the final **Draco Plate** from the stone, and turn your back on the smoke rising over the Glass Dunes below as you march straight up the Pilgrim Pass with all 17 Plates.

---

## Chapter 19–20 (Ruin Finale — Eclipse Skies over Crownhaven `893 → 495 → 491`)
*(No Festival. No cheering crowd. Every street in Crownhaven is shuttered under bruised violet-black eclipse skies.)*

### 1. The Coronation Road (`Map 893` Eighteen Gates Arch): The Last Alliance of Wardens
```
(Beneath bruised eclipse skies, three rivals who never agreed on anything stand shoulder-to-shoulder at the Arch: Commander Hollis, Captain Astrid, and Warden Juno.)
[portrait: HOLLIS, serious]
[name: Commander Hollis] I spent ten years fighting Isenmar's shields—and today I'm proud to stand beside Captain Astrid against you.
[portrait: ASTRID, angry]
[name: Captain Astrid] You stole seventeen kingdoms' lifeblood and didn't even blink at the refugees burning on the dunes!
[portrait: JUNO, sad]
[name: Juno] ...Please, \PN. For the kid who stepped off Edda's ferry in Ferrow's Landing—stop right here!

BATTLE 1A: [:COMMANDER_HOLLIS, "Hollis", 4] + [:CAPTAIN_ASTRID, "Astrid", 2] — Field: :MOUNTAIN
[portrait: ASTRID, sad]
[name: Captain Astrid] ...Hold the arch, Juno... don't let them pass...
(Party heals; `:rb_ch19_ruin_tag_done` set.)

[portrait: JUNO, angry]
[name: Juno] You broke every road we walked together. If nobody else can stop you—then I have to try!
BATTLE 1B: [:RIVAL_JUNO, "Juno", 8] — Field: :MOUNTAIN

[portrait: JUNO, sad]
[name: Juno] ...I'm sorry, Velmora...
[portrait: HOLLIS, deadpan]
[name: Commander Hollis] ...Gods help Crownhaven.
(No horn sounds. You step through the Eighteen Gates alone. `RB_CH19_STEP = 1`.)
```

### 2. Basilica Steps (`Map 495` Processional Plaza `[25, 15]`): Champion Harlan & Zygarde Complete
```
(No Festival banners. No cheering crowd. Champion Harlan stands alone at the top of the marble steps.)
(Behind him, Zygarde Complete Forme towers in silent emerald fire against the eclipse sky.)
[portrait: HARLAN, angry]
[name: Champion Harlan] I pulled you clear in Lumen, kid—and watched you throw every friend you had into the fire for power!
[portrait: HARLAN, sad]
[name: Champion Harlan] Eighteen badges meant a promise to every town that trusted you. You turned them into a crowbar.
[portrait: HARLAN, serious]
[name: Champion Harlan] Zygarde is the Guardian of Order. Neither of us is letting you cross that threshold!

BATTLE: [:CHAMPION_HARLAN, "Harlan", 2] — Field: :PRISM_ARENA · 6 mons at Lv 98–100 (Zygarde Complete 100; canLose = false)

[portrait: HARLAN, sad]
[name: Champion Harlan] ...Zygarde... forgive me... I couldn't hold the door...
(The Grand Portal swings open with a hollow groan onto the silent, empty Prism Arena. `RB_CH19_STEP = 5`, `STORY_CHAPTER = 20`.)
```

### 3. The Silent Prism Arena (`Map 491` Altar Stage): The Desperate Alliance (Orin + Reid + Tessa + Mila + Roman)
```
(Inside the empty amphitheater beneath the eclipse sky, five figures stand before the Crucible plinth.)
(Director Orin Vey stands shoulder-to-shoulder with Reid, Tessa, Mila, and Roman.)
[portrait: ORIN, serious]
[name: Director Orin] Funny how history rhymes, \PN. All five of us spent a year at each other's throats...
[portrait: ORIN, angry]
[name: Director Orin] ...until you showed us what a real tyrant looks like.
[portrait: REID, sad]
[name: Reid] I gave up everything chasing your shadow—and I'd still rather lose beside them than win like you!
[portrait: TESSA, angry]
[name: Tessa] You aren't touching the Jewel! Not while one of us can still throw a Poké Ball!
[portrait: MILA, serious]
[name: Mila] We started this circuit together—and we're ending it together if that's what it takes!
[portrait: ROMAN, angry]
[name: Roman] Shut up and battle, \PN! Let's finish this!

FIGHT 1 (Tag): [:RIVAL_TESSA, "Tessa", 4] + [:RIVAL_MILA, "Mila", 4] — Field: :PRISM_ARENA
[portrait: TESSA, sad]
[name: Tessa] ...Don't let them past you, Reid...
(Party heals; `:rb_ch20_ruin_f1` set.)

(Roman steps in front of Tessa and Mila's fallen line, coat torn, eyes burning cold.)
[portrait: ROMAN, angry]
[name: Roman] Told you back in Lumen to bring six real Pokémon. Never thought I'd wish you hadn't.
[portrait: REID, angry]
[name: Reid] One last push, Roman—shoulder to shoulder! For Ferrow's Landing!
FIGHT 2 (Tag): [:RIVAL_REID, "Reid", 6] + [:RIVAL_ROMAN, "Roman", 6] — Field: :PRISM_ARENA
[portrait: REID, sad]
[name: Reid] ...Mina... I'm sorry...
(Party heals; `:rb_ch20_ruin_f2` set.)

(Director Orin Vey steps out alone over the fractured marble—no Mandate behind him, only quiet resolve.)
[portrait: ORIN, serious]
[name: Director Orin] Every road they walked, every dream they carried—and you emptied them all to fill a belt.
[portrait: ORIN, angry]
[name: Director Orin] If there is one ounce of mercy left in Velmora, it stops you right here!
FIGHT 3 (Final Human Stand): [:DIRECTOR_ORIN, "Orin", 2] — Field: :PRISM_ARENA
[portrait: ORIN, sad]
[name: Director Orin] ...You won. Look around the stands, Champion. Not a single cheer.
(Party heals; `:rb_ch20_ruin_f3` set.)
```

### 4. Silencing The Eighteen & The Empty Plinth Ending (`:PF_RB_ENDING_RUIN`)
```
(SHOW ANIMATED STAGE TABLEAU: `Prismfall::StageTableau.show("pf_stage_ch20_prism_finale", 2.6)` → `hide`.)
(All seventeen stolen Plates slam forcefully into the Hollow Jewel Crucible with a shriek of fractured glass!)
(Under bruised eclipse skies, ARCEUS—The Eighteen—is dragged down to face the usurper alone!)

BATTLE: `Prismfall::Eighteen.battle` (swapped in place from `:ARCEUS_FINALE` by `story_zzz_eighteen.py`)

(The eighteen choruses fracture into white silence. Arceus's radiant wheel dims to cold, unmoving stone.)
(The wind dies completely across Crownhaven.)
(SHOW ENDING CARD: `pfm_card(:PF_RB_ENDING_RUIN, "RUIN ENDING — THE HOLLOW JEWEL")` — recorded by `059_RebootLedger.rb`!)
(No banners stir on the Coronation Plinth. No ferry bell rings down at Ferrow's Landing.)
(Seventeen Plates hum cold inside the stone at your feet—obedient, airless, and forever still.)
(You sit alone on the stone throne beneath a motionless, cloudless sky. No rivals. No music—only distant wind over empty marble.)
(SET `:ruin_ending_clear`, `RB_CH20_STEP = 1`.)
```
