# Pokémon Prismfall — Ground-Up Story Reboot Blueprint (Phase 1: Master Spine)

> [!IMPORTANT]
> **Living Design Document — Phase 1 (Macro Architecture).** Nothing in `story/` or `mapgen/` is modified until we lock this Master Spine together, then flesh out each Act chapter-by-chapter. Claude has been flagged with a **`P(-1)` hold** on old-canon story staging (`88955759`).

---

## 1. Locked Design Pillars (Non-Negotiable Rules)

| # | Pillar | Rule |
| :-: | :--- | :--- |
| **0** | **100% Pokémon-World Soul & Pokédex Lore** | **Zero Earth firearms, rifles, bullets, knife-fights, or mundane war-drama.** Every threat, weapon, myth, tragedy, and bond runs through **Pokémon, Moves, Fields, Plates, and canonical Pokédex biology/rumors/myths** (Lucario Aura, Honedge hilt-judgment, Hatterene emotion-silencing, Pecharunt Binding Mochi, Unown reality-writing, Silvally RKS System, Zygarde Cells, Chandelure spirit-flames, etc.). |
| **1** | **Standard Story Mode Only (For Now)** | One tightly balanced, lovingly tuned story difficulty. Hard/Classic modes deferred until Main Story is complete. |
| **2** | **Full 6-Pokémon Major Teams + Past-Cap Bosses (Act II+)** | Every Warden, Rival (from first full battle onward), Faction Admin, and Champion fields **6 Pokémon**. **From Act II onward, key story trainers/bosses CAN and SHOULD have Pokémon leveled PAST the player's level cap** (the level cap restricts the player only!). |
| **3** | **Neutral Gym 1 (Cap 20, Simple) + Veteran-Swap Animation** | **Kaito Ren (Fighting)** — 100% neutral offensively & defensively into Grass, Fire, and Water. Recognizing your `0` badges, an **in-engine advanced animation** shows Kaito recalling his 5 veteran titans and swapping in 5 rookie trainees (`Tyrogue, Mankey, Riolu, Pawmo [Iron Fist], Combusken [Speed Boost]`) — **while his veteran ace `Sawk` (`Sturdy`) stays out unaffected!** |
| **4** | **Gym 2 = Dorian (Cap 30, 6-Mon Showman)** | **Dorian Pell (Normal)** keeps his full 6-Pokémon Greatest Showman team with **Meloetta (Relic Song)** intact and fairly paced at Cap 30. |
| **5–8** | **Exact Level Cap Curve (LOCKED)** | **Gym 1:** fought at **`20`** (→ unlocks `30`) · **Gym 2 (Dorian):** fought at **`30`** (→ `35`) · **Gym 3:** **`35`** (→ `40`) · **Gym 4:** **`40`** (→ `44`) · **Gyms 5–18:** `44, 48, 52, 56, 60, 64, 68, 72, 76, 80, 83, 86, 88` → **Gym 18 fought at `90` (beating Badge 18 raises Cap to `95`!)** · **Festival of Champions:** all opponents **Lv `95`**, **Grand Final opponent Lv `100`** vs player **Cap `95`** · **Champion (Post-Game):** unlocks **Cap `100`**. |
| **9–10** | **Main Story First · Ruin Route Later** | **100% focus on Main Story** until complete. We plant clean hooks now so the future **Ruin Route** ("ulterior motive to bring all 7 kingdoms to ruin") diverges violently **before the Act V War**. |
| **11** | **~200-Hour Non-Episodic Scale** | **No "go to City A, fix City A, move to City B."** Rotating traveling companions, multi-chapter braided arcs, cities visited *before* their gyms, and choices with both **immediate** and **delayed multi-act consequences**. |
| **12** | **Deep, Grounded Human Relationships** | Interwoven bloodlines, blossoming friendships/romances/found families, and motivations rooted in backstory, tragedy, and triumph — shown through behavior, never over-explained. |

---

## 2. World Soul — How Velmora Feels 100% Like a Pokémon World

Three hundred years ago (**AF 0**), King Aurelius Aurel tried to bind **Arceus** with the Gilded Chain. Arceus broke free by shedding its **18 Plates** across Velmora; the shockwave drowned Aurelius's capital beneath the earth. Around each fallen Plate grew a living **Imprint** — an entire ecosystem shaped by that Pokémon type (endless alpine frost, a blooming garden without autumn, a twilight wood where oaths bind like Fairy magic).

Now the 18 Plates are trying to **reconverge**, causing **the Bleed**: overlapping fields that warp wild Pokémon into crystalline rages and slowly crystallize ("Fix") both humans **and their partner Pokémon** together.

### Replacing Generic Fantasy/War Tropes with Pokémon-Native Equivalents
- **Directorate Enforcement (Meridian):** No riot rifles or guns. Meridian deploys **Synchro-Collared strike units** — iron **Bastiodon / Aggron** shield formations advancing in lockstep, backed by **Magnezone, Houndoom, Bisharp, and Inteleon** charging point-blank Flash Cannons / Snipe Shots / Hyper Beams. When tragedy strikes (like the Sump Raid or a barricade breaking), it is a **collar-overclocked Pokémon beam**, not a bullet — making Meridian's abuse of Pokémon *part* of their moral horror!
- **Meridian's Superweapons:** Not "bombs" — **Plate Splitters** (devices reverse-engineered from **Zekrom's captured Dark Stone** that fracture a Plate's field energy into a catastrophic surge) and **Project NULL** (synthetic **Silvally** prototypes engineered to imitate the Unimprinted protagonist's immunity to Imprints).
- **The Hollow:** Not masked militants with explosives. Grieving trainers whose Pokémon or families were Fixed by the Bleed — fighting alongside Bleed-scarred partners (like Rowan's Phantump/Trevenant) to sabotage Lattice pylons, free collared Pokémon, and force the Accord to return the Plates. Their darkest atrocities turn out to be **Meridian false flags** triggered by Kroll's hidden Splitter cores!
- **The Seven-Kingdom War (Isenmar vs. Ashkaar):** A true **Pokémon War** — Isenmar's Ice/Sea Leviathan hosts (**Mamoswine, Lapras, Walrein, Gyarados, Cryogonal** storm-weavers carrying **Never-Melt Ice / Frost-Plate shards**) clashing across Ossaria's dunes with Ashkaar's Dragon-Rider wings (**Salamence, Flygon, Haxorus, Dragapult, Hydreigon**), spiraling until **Kyogre's primal sea** collides with **Reshiram's blue flare** and fuses the desert into glass!
- **Everyday Life & Emotion:** Humans and Pokémon share everything — a Fixed grandmother's Growlithe still warming her crystallized ankles in Mirefen; Juno's Bounsweet growing from a seed-pod into Tsareena alongside her confidence; Kestrel's Honedge born from his dead mother's Aegislash; Dorian's Meloetta choosing his seaside playhouse simply because she loved his music.

---

## 3. New 18-Gym Progression & Exact Level Cap Curve

### Why **Kaito Ren (Fighting)** Is Gym 1 (Cap 20)
Out of all 17 non-Normal types, **only four** (Fighting, Psychic, Ghost, Dark) are **100% neutral both offensively and defensively** against Grass, Fire, and Water. Ghost has frustrating early Normal-move immunity; Psychic and Dark belong to late-game mysteries (Antumbra & Underveil).
**Fighting (`Kaito Ren`)** is **100% type-neutral vs. all three starters**, delivers an iconic, welcoming **Dojo Gym 1** teaching battle stance and team fundamentals (`"Stand up. Again."`), **AND creates one of the game's greatest 80-hour payoffs**: Kaito starts as your beloved Day-1 mentor — so when you uncover **Marrowgate** in Act III (the Bleed-struck town he sealed 15 years ago on Valen's orders while his Lucario could still sense survivors inside), it shatters your trust in the Accord *personally*!

| # | Warden | Type | Venue (Kingdom) | Cap | Non-Episodic Narrative Placement |
| :-: | :--- | :---: | :--- | :---: | :--- |
| **1** | **Kaito Ren** | **Fighting** | Accord Proving Ring (Elowen Coast) | **20** | **Act I Opener.** Simple, honest Dojo gym. Your first mentor — later transfers back to Nadir's Ironreach Pit for Act II! |
| **2** | **Dorian Pell** | **Normal** | Saltmere Playhouse (Elowen) | **30** | **Act I Showcase (+10 cap jump!).** Full 6-mon Greatest Showman team w/ **Meloetta**. Mourner hijacks the Pageant; Dorian hands you Act I of the banned play *The Gilded King*. |
| **3** | **Tamsin Loom** | **Bug** | Briarwick Loomhouse (Elowen) | **35** | Double-battle weaver. First clash between Meridian's Lattice & the Hollow; Tamsin stays in your recurring ensemble! |
| **4** | **Marisol Reyes** | **Water** | Ebbmouth Harbor (Isenmar) | **40** | **Act I Climax Prelude.** Stalling tides, her Hollow brother Teo, and Kestrel's hunt lead straight to **Lumen City's Gala — where the Zap Plate Shatters BEFORE you ever fight Rook!** |
| **5** | **Rook Calder** | **Electric** | Lumen City (Zenith) | **44** | **Act II Opener.** You return to a shaken, off-camera Rook in the aftermath of the Shatter. After Gym 5, **Rook leaves his cameras behind and travels with your crew!** |
| **6** | **Sahar Ostrand** | **Ground** | Duneholt (Ossaria) | **48** | Unown murals matching Dorian's banned play; Fossil Dig Lab; Meridian's deep drills wake tremors of **Groudon**. |
| **7** | **Corvin Mott** | **Poison** | Mirefen Infirmary (Nadir) | **52** | The Quiet Ward (Fixed humans & Pokémon). Corvin's sunny apprentice **Wenlow** travels with you briefly; Juno finds Uncle Rowan's name in Corvin's ledger! |
| **8** | **Brann Holloway** | **Fire** | Cindervault Forge (Ashkaar) | **56** | Caldera tap crisis; Dominar Hrothgar demands the **Light Stone**; leads straight into the **Ironreach Conclave** (hosted by your Gym 1 mentor Kaito!), where **Rowan is unmasked as the Mourner**! |
| **9** | **Juno Hale** | **Grass** | Verdance Heartgarden (Elowen) | **60** | **Act III Opener.** Emotional centerpiece: after Rowan's arrest, **Ogerpon & the Loyal Three** expose Elowen's founding lie, and Juno claims the Meadow seat (`J3`)! |
| **10** | **Anja Sorrel** | **Ice** | Rimeholt Frozen Lake (Isenmar) | **64** | Meridian's heating Lattice cracks the glacier → **Kyogre awakens** → primal deluge hits Ossaria's sands & ignites the Isenmar–Ashkaar War! |
| **11** | **Odessa Gale** | **Flying** | Skyreach Gale Post (Zenith) | **68** | Quarantine smuggling, **Larch Papers broadcast**, Kestrel's bitter turn to Meridian, stolen dead letters from Morwen Vane! |
| **12** | **Ilsa Marr** | **Psychic** | Lucent Athenaeum (Antumbra) | **72** | Reverse Kingdom Mindscape recovers your **AF 290 memory**; Rowan's Tribunal exposes **Sable/Kroll as Meridian's mole**; **Kaito's Marrowgate secret breaks open**; **The Fault** drains the Sump! |
| **13** | **Bastian Ore** | **Rock** | Cragholm Deep Seams (Ossaria) | **76** | **Act IV.** Underground fugitive hub (Larch, Corvin's field hospital, Rimeholt refugees); Bastian's eyewitness account of Voss at AF 290; **Groudon** erupts in the Undersands! |
| **14** | **Ysolde Ashgrave** | **Ghost** | Gravenmoor Cathedral (Antumbra) | **80** | Vane Hall + Morwen's Ghost Echo reveals Morwen destroyed her own name to save 5-year-old *you*; Kestrel K6 shatters; **Giratina** boss in the Reverse Cathedral! |
| **15** | **Magnus Strade** | **Steel** | Cogsworth Foundry (Zenith) | **83** | Arbiter Engine blueprints, freeing **Zekrom** from the core, Meridian's **Sump Raid** (Wenlow's heartbreaking sacrifice protecting Quiet Ward patients!). |
| **16** | **Nyx Calloway** | **Dark** | Underveil / Drowned Aurelia (Nadir) | **86** | Descending into drowned Aurelia beneath Zenith; **Voss reveals himself as Aurelius's heir** & names the **Legend Plate shard** in your chest! |
| **17** | **Celestine Aubade** | **Fairy** | Gloaming Duskwood (Elowen) | **88** | **Act V.** **Pecharunt's** Sweetrot broken in the Lightless Deep; Celestine gives you the suppressed **Hymn of Return**; Kestrel's desperate K7 stand! |
| **18** | **Sigrun Ashfall** | **Dragon** | Wyrmrest Citadel (Ashkaar) | **90** | Sigrun defies her father, wakes **Reshiram** at Wyrmscar Rift, and flies with you into the **Battle of the Glass Dunes** (Kyogre vs. Reshiram)! **Post-Gym 18 raises Cap to 90 → Pre-Festival arc raises Cap to 95.** |
| **Final** | **Festival of Champions** | **All 18** | Crownhaven Prism Arena | **95** *(Boss 100!)* | 16-entrant Lv 95 tournament (Juno, Kaito, Odessa, Nyx, Kestrel, Valen) → **Grand Final opponent Lv 100 vs your Cap 95** → Voss hijacks the Arena → **Arceus 18-Plate Finale** → **Champion unlocks Cap 100!** |

---

## 4. The Rotating Ensemble & Deep Human Relationship Web

### Rotating Traveling Companions (Never Frozen in One City!)
Rather than traveling solo from town to town, **2–4 allies actively travel, camp, clash, and grow alongside you** in each Act:
- **Act I (Foundations & Innocence):** **Juno + Kestrel** (with **Kaito** mentoring early, **Professor Larch** checking in, and **Tamsin** joining the road to Ebbmouth/Lumen after her crisis!).
- **Act II (Cracks in the Light):** **Juno + Rook** (off-camera and searching for who he really is after Lumen) + **Wenlow** (Corvin's bright apprentice tagging along between Mirefen and Ironreach) + **Kestrel** oscillating between rival and reluctant ally.
- **Act III (Fracture & Betrayal):** **Odessa** (air-smuggling you past quarantine) + **Ilsa** (drawn out of her ivory tower by her father's secrets) + **Juno** (now juggling her new Warden burden) as **Kestrel** breaks away into Meridian's orbit.
- **Act IV (Underground & Reckoning):** **Nyx + Corvin + Bastian + Marisol** (unlikely allies from four different kingdoms sharing a fugitive camp in Cragholm & the Sump!).
- **Act V (War & Convergence):** **Sigrun + Ilsa + Redeemed Kestrel + Juno** — the full ensemble converging on the Glass Dunes and Crownhaven!

### Interlocking Bloodlines & Hidden Histories (Why Every Character Acts the Way They Do)
```mermaid
flowchart LR
  Valen["Valen Corrigan (Sovereign)"] ---|"Estranged father/daughter"| Ilsa["Ilsa Marr (Psychic)"]
  Valen ---|"Best friend & AF 280 rival"| Brann["Brann Holloway (Fire)"]
  Valen ---|"Mentor & chosen heir"| Sigrun["Sigrun Ashfall (Dragon)"]
  Valen ---|"Gave Marrowgate order (AF 285)"| Kaito["Kaito Ren (Gym 1 Fighting)"]
  Ilsa ---|"Resentment -> Sisterhood"| Sigrun
  Hrothgar["Dominar Hrothgar"] ---|"Father/daughter"| Sigrun

  Ines["Ines (PC's late Mother)"] ---|"Prism Choir best friends"| Morwen["Morwen Vane (Late Ghost Warden)"]
  Morwen ---|"Mother / Son"| Kestrel["Kestrel Vane (Rival)"]
  Morwen ---|"Partner / Step-mother"| Ysolde["Ysolde Ashgrave (Ghost)"]
  PC["Protagonist"] ---|"Toddler friends at AF 290!"| Kestrel

  Juno["Juno Hale (Rival -> Grass)"] ---|"Niece / Uncle"| Rowan["Rowan Ashby (The Mourner)"]
  Juno ---|"Opposites -> Slow-burn bond"| Kestrel

  Voss["Aurelian Voss (Meridian CEO)"] ---|"Former Lattice co-inventors"| Larch["Prof. Imelda Larch"]
  Voss ---|"Heir of Gilded King vs Sworn Guard"| Nyx["Nyx Calloway (Dark)"]
  Nyx ---|"Sharp exes / Smuggler allies"| Odessa["Odessa Gale (Flying)"]

  Rook["Rook Calder (Electric)"] ---|"Slow-burn romance/growth"| Tamsin["Tamsin Loom (Bug)"]
  Marisol["Marisol Reyes (Water)"] ---|"Older sister / Hollow brother"| Teo["Teo Reyes (Hollow)"]
  Teo ---|"Childhood dock friends"| Wenlow["Wenlow (Corvin's Apprentice)"]
  Corvin["Corvin Mott (Poison)"] ---|"Found father / son"| Wenlow
```

### Six Blossoming On-Screen Relationships (Across ~200 Hours)
1. **Juno ↔ Kestrel (Opposites to Fierce Protectors):** Start Act I constantly clashing (plant-facts optimist vs. sharp-tongued loner); bond in Act II–III when *both* lose the people they idealized (Rowan unmasked, Morwen's true sacrifice); develop genuine slow-burn care that makes Kestrel's Act IV heel-turn hurt Juno *personally*.
2. **Rook ↔ Tamsin (Broken Star & Anxious Weaver):** After Lumen shatters Rook's influencer persona, he travels incognito with you and Tamsin. Tamsin's blunt, zero-glamour honesty punctures his fake charm; Rook's loud, unconditional hype helps Tamsin find her spine against Meridian and Queen Maelis — blossoming into the game's warmest, funniest slow-burn romance.
3. **Ilsa ↔ Sigrun (Two Daughters of Crowns):** Ilsa resents Sigrun because Valen pushed his real daughter away to protect the Crown, then mentored Sigrun as his heir. Forced together in Act IV–V, they realize *both* their fathers (Valen & Hrothgar) loved power and duty more than their daughters — forging a fierce sisterhood that changes the Festival finale.
4. **Corvin ↔ Wenlow (Found Father & Son):** Corvin hides behind dark medical wit because he's terrified of watching another person turn to crystal. Wenlow — Teo's childhood friend from the docks — refuses to let Corvin stay cold, dragging him to eat and laugh. When Wenlow dies shielding Quiet Ward patients from Meridian's collar-overclocked raid in Act IV, Corvin's grief becomes the emotional nuclear core of the endgame.
5. **Voss ↔ Professor Larch (Broken Dreamers):** Twenty years ago, young linesman Aurelian Voss and brilliant engineer Imelda Larch co-invented the Lattice together — genuinely fond of each other, convinced they were ending Velmora's suffering. When Larch found the Bleed curve and walked away while Voss doubled down, neither ever fully got over the other. Their Act III–V confrontations hit with *Arcane* Jayce/Viktor ache.
6. **PC's Companion Bond Arcs (Multi-Stage Hangouts):** Across 200 hours, the PC builds real, evolving relationships (best-friend or slow-burn romantic paths with key age-peer companions, plus deep mentorships with Kaito, Larch, Corvin, Bastian, and Dorian) that unlock tag battles, unique camp banter, main-story dialogue shifts, and bespoke epilogues!

---

## 5. How the 5 Acts Interlock (~200-Hour Braided Architecture)

Instead of 18 isolated "fix this city" episodes, **8 long-running threads braid across all 5 Acts** — with **both immediate payoffs AND delayed 50-to-100-hour domino consequences**:

1. **Act I — *The Last Ferry* (Prologue + Gyms 1–4 · Caps 20 → 40 · ~35h)**
   - **Feel:** Warm, wondrous Pokémon adventure (Rejuvenation / ATLA Book 1 energy) with eerie cracks underneath.
   - **Non-Episodic Twist:** You train under **Kaito (Gym 1)**, dazzle in **Dorian's Playhouse (Gym 2)** where the Mourner crashes the pageant and Dorian slips you Act I of *The Gilded King*, unravel **Tamsin's Loomhouse crisis (Gym 3)**, and navigate **Marisol & Teo's Ebbmouth tensions (Gym 4)** — **culminating at Meridian's Lumen Gala, where the Zap Plate Shatters BEFORE you can fight Rook!** Your friendly Act I acquaintance Dex is crystallized mid-sentence, Rook breaks on live camera, and Sovereign Valen hands Meridian emergency powers.
   - **Delayed Domino Seeds Planted Here:** Your treatment of Tamsin's contract (public vs. quiet), Teo's Hollow cell, Dorian's play fragment, Dex's last words, and Kaito's training philosophy ALL mutate in Acts II–V!

2. **Act II — *Imprints* (Gyms 5–8 · Caps 44 → 56 · ~40h)**
   - **Feel:** The bright adventure darkens; your traveling crew shifts (**Rook joins you off-camera**, **Wenlow** tags along from Mirefen).
   - **Arc:** You face a humbled **Rook (Gym 5)** in darkened Lumen, uncover **Sahar's Unown murals & Groudon's stirring (Gym 6)**, witness the heartbreaking Pokémon+human **Quiet Ward under Corvin (Gym 7)** where Juno finds Rowan's name, and battle through **Brann's Cindervault caldera crisis (Gym 8)** as Dominar Hrothgar threatens war — climaxing at the **Ironreach Warden Conclave** (hosted by your Gym 1 mentor **Kaito**!), where Sable triggers a Splitter attack, the Mourner shields the crowd, and his mask breaks to reveal **Rowan Ashby** right in front of Juno!

3. **Act III — *Fault Lines* (Gyms 9–12 · Caps 60 → 72 · ~45h)**
   - **Feel:** Everything splits open — kingdoms arm, friendships fracture, the truth bites back.
   - **Arc:** **Juno** inherits Verdance amid **Ogerpon & the Loyal Three's** revelation (Gym 9 — exposing Elowen's founding lie!), **Anja's** suppressed Lattice data cracks Lake Rime and wakes **Kyogre** (Gym 10 — flooding Ossaria's dunes and igniting the Isenmar–Ashkaar War!), **Odessa** helps Larch broadcast the **Larch Papers** before Kestrel turns to Meridian and steals Morwen's dead letters (Gym 11), and **Ilsa** takes you through the Reverse Kingdom's **Mindscape** (Gym 12) where you recover the AF 290 Fracture memory, expose **Sable/Kroll** at Rowan's Tribunal, **AND face the devastating truth of Kaito's Marrowgate secret!** Act III ends with Meridian test-firing the Cogsworth core — triggering **The Fault**, draining the Sump overnight to expose drowned Aurelia.
   - **Future Ruin Route Divergence Point (Parked per Rule #10):** End of Act III / Early Act IV is where the future Ruin Route will snap irreversibly off the Main Story *before* the Act V War!

4. **Act IV — *The Drowned Crown* (Gyms 13–16 · Caps 76 → 86 · ~40h)**
   - **Feel:** Desperate underground alliance (*Arcane* Act 3 / *Desolation* gravity) where former rivals share one campfire.
   - **Arc:** **Bastian's** Cragholm seams shelter Larch, refugees, and Corvin's field ward as **Groudon** erupts in the Undersands (Gym 13); **Ysolde's** Gravenmoor Cathedral replays Morwen's sacrifice for toddler-you, breaking Kestrel open before **Giratina** tears the Veil (Gym 14); **Magnus's** Cogsworth Foundry reveals the Arbiter Engine, **Zekrom** is freed from the core, and Meridian's collar-overclocked **Sump Raid** claims **Wenlow's** life (Gym 15); finally **Nyx** guides you into **Drowned Aurelia** (Gym 16), where **Voss** stands in the Gilded King's throne room, reveals your **Legend Plate shard**, and shows how your badge case recorded every seal for him.

5. **Act V — *Sovereign* (Gyms 17–18 + Festival of Champions · Caps 88 → 95 vs Lv 100 Boss · ~40h)**
   - **Feel:** Mythic Pokémon climax where every 200-hour bond, choice, and rivalry pays off!
   - **Arc:** You break **Pecharunt's** Sweetrot in the Lightless Deep and receive the suppressed **Hymn of Return** from **Celestine** (Gym 17) as Kestrel makes his last desperate K7 stand; **Sigrun** defies her father at Wyrmrest (Gym 18), wakes **Reshiram**, and flies with you into the **Battle of the Glass Dunes** (Kyogre's sea colliding with Reshiram's fire — resolved differently based on your Act II–IV choices!).
   - **Festival of Champions (Crownhaven):** Dorian stages the uncensored *The Gilded King* on the Night of Masques; Ilsa & Sigrun forge their truce; every entrant battles at **Lv 95** (Juno, Kaito's full Mega Lucario redemption rematch, Odessa, Nyx, Redeemed Kestrel tearing off his Meridian gauntlet!).
   - **Grand Final (Player Cap `95` vs. Lv `100` Sovereign Valen / Final Boss!):** The ultimate tactical underdog showdown! Then Voss hijacks the Prism Arena with the Arbiter Engine & Silvally — Valen burns out holding the ring — you battle the bound 18-Plate **Arceus** — and your spoken choice (**Homecoming** vs. earned grey/bad branches) decides Velmora's fate, **unlocking Cap `100` & the full Post-Game!**

---

## 6. Ruin Route Hook Architecture (Strictly Parked Until Main Story Is 100% Complete!)

Per Rules #9 & #10, we will **not** script or stage Ruin Route until Main Story (Prologue → Champion → Post-Game) is finished. We simply reserve clean **Ruin Divergence Seeds** inside Acts I–III so that later, a player pursuing the ulterior motive of **bringing all seven kingdoms to ruin** can:
- Quietly sabotage trust between Wardens, feed the Isenmar–Ashkaar escalation on purpose, exploit the Hollow & Meridian against each other, and lock into an irreversible **Point of No Return before the Act V War** — turning the second half of the game into a chilling, mastermind-driven collapse of all 7 kingdoms!

---

## Key Open Questions for Reuben (Phase 1 Sign-Off)

1. **Gym 1 = Kaito Ren (Fighting, Cap 20) & Gym 2 = Dorian Pell (Normal, Cap 30):** Does Kaito as your Day-1 neutral-matchup Dojo mentor (whose Marrowgate secret explodes 80 hours later!) + Rook shifting to Gym 5 (so you experience Lumen's Shatter *before* his gym) feel right to you?
2. **Level Cap Clarification on Gym 18:** Do you want **Gym 18 fought at Cap 90** (then raising to **95** for the Festival), or **Gym 18 fought at Cap 86/88** so **beating Gym 18 raises your cap to 90** (and a pre-Festival arc raises it to **95**)?
3. **Relationship Web & Blossoming Bonds:** Which dynamics in Section 4 excite you most (e.g., *Juno/Kestrel*, *Rook/Tamsin*, *Ilsa/Sigrun*, *Corvin/Wenlow*, *Voss/Larch*, *PC toddler-history with Kestrel*) — and are there any character relationships, family ties, or romance options you specifically want added, changed, or cut?
4. **Once we lock Phase 1**, should we immediately drill into **Phase 2: Act I Deep Design (Prologue + Chapters 1–5, Caps 20 → 40)** beat by beat?
