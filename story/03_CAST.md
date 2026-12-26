# Story Bible 03: Cast & Relationship Web

> **SUPERSEDED (2026-12-26).** This is the story before the December reboot: do not build, cite or review from it. The built story is `story/50` to `70_REBOOT_SCRIPT_*.md`; the story that ships is v8 (`CANON.md` section 3). See `CANON.md` at the repository root.

> **Canonical Lock:** 2026-12-07 Story Reboot Master Bible (`00_MASTER_SPINE.md` – `05_ACT_V_SOVEREIGN_AND_POSTGAME.md`).
> **Team Rules:** Standard Story Mode only. Every Warden, Rival (from first full battle onward), Admin, Festival entrant, and Boss fields **6 Pokémon**. From **Act II onward**, key story trainers, rivals, admins, and bosses field Pokémon **leveled PAST the player's level cap** (`+2` to `+5` above cap; Grand Final Valen **Lv 100** vs. player **Cap 95**).
> **Trainer IDs:** `LEADER_<FIRSTNAME>`, `RIVAL_KESTREL`, `RIVAL_JUNO`, `CHAMPION_VALEN`, `HOLLOW_*`, `MERIDIAN_*`, `FESTIVAL_<NAME>`. Every character below is 100% original; sister-game cameos are optional post-game rifts (`design/CAMEOS.md`).

---

## 1. The Interlocking Relationship Web

```mermaid
flowchart LR
  Valen["Valen Corrigan (Sovereign)"] ---|"Estranged father / daughter"| Ilsa["Ilsa Marr (Gym 12 Psychic)"]
  Valen ---|"Best friend & AF 280 rival"| Brann["Brann Holloway (Gym 8 Fire)"]
  Valen ---|"Mentor & chosen heir"| Sigrun["Sigrun Ashfall (Gym 18 Dragon)"]
  Valen ---|"Gave Marrowgate order (AF 285)"| Kaito["Kaito Ren (Gym 1 Fighting)"]
  Ilsa ---|"Resentment -> Sisterhood"| Sigrun
  Hrothgar["Dominar Hrothgar"] ---|"Father / daughter"| Sigrun

  Ines["Ines (PC's late Mother)"] ---|"Prism Choir best friends"| Morwen["Morwen Vane (Late Ghost Warden)"]
  Morwen ---|"Mother / Son"| Kestrel["Kestrel Vane (Rival)"]
  Morwen ---|"Partner / Step-mother"| Ysolde["Ysolde Ashgrave (Gym 14 Ghost)"]
  PC["Protagonist"] ---|"Toddler friends at AF 290!"| Kestrel

  Juno["Juno Hale (Rival -> Gym 9 Grass)"] ---|"Niece / Uncle"| Rowan["Rowan Ashby (The Mourner)"]
  Juno ---|"Opposites -> Slow-burn bond"| Kestrel

  Voss["Aurelian Voss (Meridian CEO)"] ---|"Former Lattice co-inventors"| Larch["Prof. Imelda Larch"]
  Voss ---|"Heir of Gilded King vs Sworn Guard"| Nyx["Nyx Calloway (Gym 16 Dark)"]
  Nyx ---|"Sharp exes / Smuggler allies"| Odessa["Odessa Gale (Gym 11 Flying)"]

  Rook["Rook Calder (Gym 5 Electric)"] ---|"Slow-burn romance / growth"| Tamsin["Tamsin Loom (Gym 3 Bug)"]
  Marisol["Marisol Reyes (Gym 4 Water)"] ---|"Older sister / Hollow brother"| Teo["Teo Reyes (Hollow)"]
  Teo ---|"Childhood dock friends"| Wenlow["Wenlow (Corvin's Apprentice)"]
  Corvin["Corvin Mott (Gym 7 Poison)"] ---|"Found father / son"| Wenlow
```

### Six Blossoming On-Screen Relationships (Across ~200 Hours)
1. **Juno ↔ Kestrel (*Opposites to Fierce Protectors*):** Begin Act I trading barbs (plant-fact optimist vs. sharp-tongued loner); crack open during Ch2's Thistledown Manor squall and Ch7's Duneholt truce when both confront losing the people they idealized (Rowan unmasked, Morwen's truth); develop deep slow-burn care that makes Kestrel's Act III–IV Meridian turn hurt Juno personally.
2. **Rook ↔ Tamsin (*Broken Star & Anxious Weaver*):** Collide in Ch5 when Tamsin's measuring tape tangles Rook's Rotom drone and her zero-glamour honesty punctures his influencer smile; in Ch6's blackout she refuses to let him drown in guilt over Dex, and he hands her his holo-visor and backup Rotom-relay before joining your road crew — growing through Rotom-letters and Act III–V reunions into the game's warmest, funniest slow-burn romance.
3. **Ilsa ↔ Sigrun (*Two Daughters of Crowns*):** Ilsa resents Sigrun because Valen pushed his real daughter away to protect the Crown, then mentored Sigrun as his heir. Forced together in Acts IV–V, both realize their fathers (Valen & Hrothgar) loved crowns and duty more than their daughters — forging a fierce sisterhood that transforms Crownhaven's finale.
4. **Corvin ↔ Wenlow ↔ Teo (*Found Father & Son + Dockside Brotherhood*):** Wenlow debuts in Ch4 on Ebbmouth's docks as Teo's sunny, clumsy childhood friend dreaming of studying medicine. Reunited in Mirefen (Ch8), Wenlow refuses to let Corvin hide behind cold medical sarcasm, nagging him to eat and laugh. When Wenlow dies shielding a Quiet Ward stretcher during Meridian's collar-overclocked Sump Raid (Ch16), Corvin's grief becomes the emotional nuclear core of the endgame.
5. **Aurelian Voss ↔ Professor Imelda Larch (*Broken Dreamers*):** Twenty years ago, young linesman Voss and brilliant engineer Larch co-invented the Lattice together — genuinely fond of each other, convinced they were ending Velmora's winter hunger. When Larch discovered the Bleed acceleration curve in AF 292 and walked away while Voss doubled down, neither ever fully got over the other. Their Ch5 balcony clash and Act IV–V confrontations ache with *Arcane*-grade tragedy.
6. **Odessa ↔ Nyx (*Sharp Exes & Smuggler Allies*) + PC Companion Bond Arcs:** Odessa and Nyx trade razor-edged insults while quietly risking their lives running covert routes between Skyreach and the drained Sump. Meanwhile, the PC builds multi-stage Quiet Hours hangouts (deep friendships or slow-burn romantic arcs with key age-peer companions, plus rich mentorships with Kaito, Larch, Corvin, Bastian, and Dorian) that unlock tag battles, camp banter, story shifts, and bespoke epilogues.

---

## 2. THE PROTAGONIST (PC)

- **Age 15.** Born in Lower Crownhaven, AF 285; raised in an unnamed coastal fishing village across the Hallow Strait after their mother **Ines** (a Prism Choir cantor and best friend of **Morwen Vane**) fled Velmora on Captain **Edda Morrow's** night ferry in AF 290.
- **Unimprinted (`NULL`):** Meridian's Porygon-linked dock scanner shrieks static and prints `NULL`. They walk through Bleed Veils untouched, calm Bleed-frenzied Pokémon with a touch, and carry a colorless star-shaped scar beneath their sternum — hiding a **splinter of Arceus's Legend Plate**. In Ch1, **Kaito's Riolu** senses their Aura as *"silence."*
- **Toddler History (AF 290):** At age five, the PC was **six-year-old Kestrel Vane's** toddler best friend in Crownhaven's Basilica — recovered in Ch13's Mindscape and confirmed by childhood drawings in Ch15's Vane Hall.
- **Ines's Final Letter (Key Item):**
  > *"Go to Imelda Larch at Ferrow's Landing, before they close the strait. Don't let anyone scan you. Don't go to Crownhaven. I'm sorry I never told you why. I wanted one of us to have an ordinary life. — Mum."*
- **Voice & Four Authored Speech Beats:** Mostly silent, shaping relationships through kind / blunt / silent dialogue options, but speaking full authored lines at four turning points:
  1. **Ch13 (Lucent Mindscape):** Answering their five-year-old self.
  2. **Ch15 (After Kestrel `K6`):** Choosing what to say to a shattered Kestrel.
  3. **Ch20 (Valen's Private Audience):** Answering Valen's confession of the Crown.
  4. **Ch21 (Before Freed Arceus):** Speaking Velmora's fate aloud.

---

## 3. RIVALS

### Kestrel Vane — `RIVAL_KESTREL`
- **Age 16.** Lean, sharp-featured, wearing his late mother **Morwen Vane's** too-big black coat. Unconsciously taps two fingers over his sternum when angry — the exact spot of the PC's star-shaped scar.
- **Background:** Son of disgraced Ghost Warden **Morwen Vane** (stripped of her seat in AF 290 for the Glassfall, died AF 296), raised in Ferrow's Landing's lighthouse by sharp-tongued grandmother **Hesper Vane**. Was six at AF 290 and has a recurring dream of *"a kid made of light"* — his forgotten toddler friend, the PC.
- **Pokédex-Lore Partner Arc (`Honedge → Doublade → Aegislash`):** In Ch4, Hesper gives him a **Honedge** born from Morwen's own Aegislash. Per canonical Pokédex lore (*drains the spirit of unworthy hands; tests true leadership*), Honedge's blue sash literally **flinches away** whenever Kestrel fights out of spite or wears Voss's Meridian Resonance Gauntlet — refusing to accept his hand until **K8** at Crownhaven!
- **Voice:**
  - *(K1)* *"Fair fights are for people with a safety net."*
  - *(K8, ripping off the gauntlet)* *"Ten months ago I told you I don't do fair fights. Turns out I lied. If I beat you, I beat YOU!"*
- **Arc by Rival Slot:**
  - **K1 (Prologue, Tidewatch):** Grabs the counter-starter; sparks immediate rivalry.
  - **K2 (Ch4, Ebbmouth Causeway — Full 6-Mon, Lv 36–39):** Debuts Morwen's child **Honedge** (whose sash recoils from his force).
  - **K3 (Ch7, Duneholt Ossuary — Past-Cap Lv 47–50 vs. Cap 48):** **Doublade** battles furiously; mask slips as he confesses he believes the Mourner is Morwen alive. **Juno** offers gentle empathy — their first true truce.
  - **K4 (Ch9B, Ironreach Pit — Past-Cap Lv 57–59 vs. Cap 56):** Clashes in the Pit final, then fights beside you in the **PC + Kestrel vs. Sable + Teo** tag battle — only to collapse to his knees when the Mourner's broken mask reveals Rowan, not Morwen.
  - **K5 (Ch12, Skyreach Dead-Letter Archive — Past-Cap Lv 70–72 vs. Cap 68):** Wearing Voss's Meridian Resonance Gauntlet in exchange for *"the full AF 290 dossier,"* he steals Morwen's dead letters to "I." and breaks the Act I trio in half.
  - **K6 (Ch15, Gravenmoor Cathedral — Past-Cap Lv 82–84 vs. Cap 80):** Watches Morwen's Chandelure spirit-echo prove she destroyed her own name *to save 5-year-old you*; fights raw and sobbing; Ysolde places Morwen's Mismagius and sealed letter before him.
  - **K7 (Ch18, Gloaming Road — Past-Cap Lv 90–92 vs. Cap 88):** Blocks your path out of terror for your life (*"Voss wants a battery, Valen wants a prison guard, the Hollow want a wrecking ball! Let ME win the Festival and end it!"*). Pressing Morwen's Keystone Ring into his palm seals his redemption.
  - **K8 (Ch20, Festival Semifinal — Lv 95):** Tears the Meridian Gauntlet off mid-match; **Aegislash ("Morwen")** chimes gold and settles cleanly into his palm; Mega-evolves **Scizor** with Morwen's Ring! Afterward he finally reads Morwen's letter on the tunnel bench and fights beside you in Ch21's hijack tag battle.
- **Full 6-Pokémon Peak Team:** Counter-Starter · `Staraptor` · `Mega Scizor` *(via Morwen's Ring)* · `Weavile` · `Mismagius` *(inherited from Morwen/Ysolde)* / `Hydreigon` · **Ace: `Aegislash`**.

### Juno Hale — `RIVAL_JUNO` / `LEADER_JUNO` (Gym 9 — Grass — Cap 60)
- **Age 15.** Warm, freckled, frizzy auburn hair beneath a tilted wreath of **Ever-Bloom** blossoms from her Aunt Elin's Bride Tree (they never wilt), outgrown flower-girl dress with let-down hem, gardening gloves clipped to her sash, and a satchel of tiny-handwriting seed packets. Professor Larch's assistant at Tidewatch Station.
- **Background:** Raised on Hale's Bramble berry farm by loving parents **Wenna & Coll Hale**; spent childhood summers in Verdance with **Uncle Rowan Ashby** and **Aunt Elin** (Fixed into the Bride Tree in AF 288). Does **not** take a Sanctuary starter — brings her own **Lv 5 Bounsweet (`"Sweetpea"`)** from Uncle Rowan's greenhouse and challenges you to your friendly first 1v1 battle (`J0`).
- **Arc Across Acts I–V:**
  - **Act I (Ch1–5):** Your sunny anchor on the road; shares Aunt Elin's story over Saltmere salt-caramel (Ch2); bonds with Kestrel through Thistledown's ghost chaos and breakwater arguments; fights beside you in Lumen's vault (Ch5).
  - **Act II (Ch6–9):** Travels with you and Rook; comforts Kestrel in Duneholt (Ch7); discovers Rowan's Zap-burn in Corvin's Mirefen ledger and challenges you to tearful **`J2` (Past-Cap Lv 51–53 vs. Cap 52)** in panic (Ch8); watches Rowan's mask shatter at Ironreach (Ch9B).
  - **Act III (`J3` — Gym 9, Verdance Heartgarden, Cap 60):** Steps up against Queen Maelis's Thornguard and Meridian; repels the **Loyal Three** beside **PC + Ogerpon** (who bonds with her as her quiet protector); claims the **Bloom Seal** seat (*"I didn't want this seat. I wanted him in it. Please don't go easy on me — I'll cry either way."*).
  - **Act IV–V (`J4` — Festival Round of 16, Lv 95):** Confident leader of the Greenward bloc; battles you with joyful tears (`Tsareena, Mega Gardevoir "Veil", Ogerpon` if trusted), and is the **first Warden to release her Plate** (*"Verdance has never had an autumn. I'd like to see one."*). In *Homecoming*, Aunt Elin wakes under Verdance's first autumn as Juno's wreath finally wilts.
- **Gym 9 Locked 6-Mon Team (Cap 60):** `Whimsicott (58)` · `Florges "Everbloom" (58)` · `Lilligant (59)` · `Shiinotic (59)` · `Roserade (59)` · **Ace: `Tsareena "Sweetpea" (60)`** *(grown from her Prologue Lv 5 Bounsweet — Juno never picks a starter!)*.

---

## 4. THE THREE POWERS

### Aurelian Voss — CEO of Meridian Concord (`MERIDIAN_VOSS` · Lv 100 Boss)
- **Age 47.** Silver at the temples, immaculate charcoal suit with a single gold sunburst pin, warm handshake, never raises his voice, drinks tea from a chipped linesman's mug. Chairs both Meridian and the Zenith Council.
- **True Story & Shared Past with Larch:** Last heir of **House Aurel** (the Gilded King's line). Twenty years ago, young linesman Voss and brilliant engineer **Imelda Larch** co-invented the Lattice together — genuinely fond of each other, dreaming of ending Velmora's poverty. When Larch found the Bleed curve and walked out in AF 292, Voss chose ambition over conscience. In AF 290 his Basilica resonance array cracked Valen's Crown; in the Prologue he gifts you a gleaming **Meridian Badge Case** secretly calibrated to map your Legend shard across all 18 badges.
- **Voice:** *"Somebody should be kind to you on a day like this."* / *"You do not ask permission from the dark to strike a match."* / *"You carried my key through eighteen doors. Let me show you what it opens."*
- **Locked Lv 100 Hijack Team (`:PRISM_ARENA`):** `Klinklang (98)` · `Magnezone (98)` · `Porygon-Z (99)` · `Golurk (99)` *(dredged from Aurelia)* · `Archaludon (99)` · **Ace: `Silvally "Project NULL" (100)`** *(RKS System dynamically shifting types via Meridian Memory Discs to match active Plate fields!)*.
- **Fate:** Struck by Arceus's recoil when he commands the chains; if shielded (`PC_SPARED_VOSS`), he survives crippled in a cell and asks in the post-game to see one un-powered sunrise.

### Valen Corrigan — Sovereign of the Accord (`CHAMPION_VALEN` · Lv 100 Grand Final Boss!)
- **Age 58.** Broad-shouldered, close-cropped white hair, white Sovereign's robes, and a **single grey glove on his left hand** hiding an arm crystallized solid to the shoulder.
- **History & Relationships:** Won AF 270 alongside **Zygarde**, defended AF 280 against best friend **Brann Holloway**, ordered **Kaito Ren** to seal Marrowgate in AF 285, scapegoated **Morwen Vane** in AF 290, pushed away his own daughter **Ilsa Marr** to shield her from the Crown, and mentored **Sigrun Ashfall** as his heir until he realized she wouldn't survive the cracked Crown either.
- **Voice:** *"Every ten years Velmora endures. You noticed I never said thrives."* / *"Go. Free it. I'll hold the door — I've had thirty years of practice."*
- **Locked Lv 100 Grand Final Team (vs. Player Cap `95`!):** `Bronzong (98)` · `Lapras (98)` · `Kingdra (99)` · `Volcarona (99)` · `Mega Gallade (99)` · **Ace: `Zygarde 50% → Complete Forme (100)`**.
- **Fate:** Burns out into quiet light holding the Concordance Ring open during the Arceus climax — reconciled with **Ilsa** (*"Little owl..."*) and **Sigrun** at his side if earned.

### Rowan Ashby — The Mourner (`HOLLOW_MOURNER`)
- **Age 52.** Verdance's beloved Grass Warden for 24 years, Juno's gentle uncle, soil always under his nails. His wife **Elin** was Fixed into the Bride Tree in AF 288. Behind an ash-bark mask modeled on Ogerpon (voice doubled by a Chimecho resonance plate), he leads the Hollow — horrified when Sable's Splitter causes the Lumen Shatter and burns his left palm. Unmasked at Ironreach (Ch9B) shielding spectators with **Trevenant** (grown from his Ch1 rescued **Phantump**). Reforms the maskless **Lantern Hollow** after Ch13's Tribunal and Fault.
- **Team:** `Shiftry` · `Cacturne` · `Gourgeist` · `Abomasnow` · `Breloom` · **Ace: `Trevenant`**.

---

## 5. MENTORS, TRAVELING ALLIES & HEART ANCHORS

### Professor Imelda Larch — Tidewatch Station (Ferrow's Landing)
- **Age 56.** Wiry, grey braid, oilskin coat, reading glasses on a chain, bitter kelp-tea addict. Runs the **Wayfarer Sanctuary** (explaining why every foreign starter is available).
- **Secret & Arc:** Co-invented the Lattice twenty years ago alongside young **Aurelian Voss**, resigned in AF 292 when he buried her Bleed report. Broadcasts the **Larch Papers** from Odessa's Stormwatch Spire (Ch12), is framed by Kroll's Splitter false flag, shelters in Bastian's Cragholm seams (Ch14) where she dismantles your badge case's telemetry, and adjusts your collar in the Crownhaven tunnel (Ch21): *"You're fifteen, carrying a piece of heaven, and you still forgot a warm coat. Go win."*

### Wenlow — Corvin's Apprentice & Ebbmouth Dock-Boy *(Unpreventable Act IV Sacrifice)*
- **Age 17.** Clumsy, radiant, band-aids in every pocket, endlessly optimistic.
- **100-Hour Arc:**
  - **Ch4 (Ebbmouth Debut):** Introduced early on Mill Quay as **Teo Reyes's** childhood dock-friend, patching up bruised wild Wingull and dreaming of apprenticing under Dr. Corvin Mott in Mirefen.
  - **Ch8 (Mirefen Reunion):** Joyfully reunited as Corvin's apprentice inside the Quiet Ward, melting Corvin's dark cynicism by dragging him to eat dinner and tripping with MooMoo Milk trays.
  - **Ch9 (Traveling Companion):** Travels with PC, Juno, and Rook to Cindervault and Ironreach, risking himself to help childhood friend Teo during the Conclave crisis.
  - **Ch16 (The Sump Raid — 100% Pokémon-Native Tragedy):** During Meridian's collar-overclocked raid on Nadir, Wenlow throws himself and his bruised **Chansey / Audino** in front of a Quiet Ward stretcher carrying a crystallized child, holding up a Protect barrier as a runaway collar-overclocked **Magnezone / Houndoom** unleashes an overloaded **Hyper Beam / Zap Cannon**. Silent white-out — only a cracked Lattice collar and Corvin's shaking hands holding Wenlow's dropped bandage tin.

### Captain Edda Morrow — *The Dovetail*
- **Age 64.** Gold tooth, Lapras tattoo, rough voice hiding fierce tenderness. Smuggled Ines and five-year-old PC out on the AF 290 night ferry on Morwen's coin; brings you back on the last ferry in AF 300; later captains the dive barge down into Drowned Aurelia (Ch17) and evacuates Crownhaven (Ch21).

### Brother Wick (`HOLLOW_WICK`) & Calla Wren
- **Brother Wick (70):** Gentle, one-eyed defrocked Prism Choir elder with his blind `Noctowl / Xatu` and Psychic/Ghost squad; co-founded the Hollow with Rowan and bridges to Celestine's Hymn of Return.
- **Calla Wren (26):** Voss's immaculate executive aide who runs the Prologue dock scanner; quietly defects across Acts III–V, leaking Spire footage to Rook and risking her life to smuggle arena power schematics to Larch at the Night of Masques (`:ch20_calla`).

---

## 6. THE EIGHTEEN WARDENS (LOCKED 1–18 ORDER)

### 1. Kaito Ren — Fighting — `LEADER_KAITO` — Cap `20` *(Promise Seal)*
- **Venue & Field:** **Accord Proving Ring (Elowen Coast)** in Act I (`:COLOSSEUM` sunlit rookie dojo) → transfers back to **Nadir's Ironreach Pit** to host Act II's Warden Conclave!
- **Age 39.** Ex-Wardguard Captain, jaw burn-scar, training wraps always on, laconic and fiercely honorable (`"Stand up. Again."`).
- **80-Hour Delayed Secret (`Marrowgate`, AF 285):** Sealed a Bleed-struck border town with living survivors inside on Valen's orders while his partner **Lucario** sensed Aura knocking behind the iron gate. **Act I Pokédex Foreshadowing:** His veteran **Sawk** stands silent night-watch outside his door, and his young **Riolu** refuses to sleep in rooms with iron latches and flinches at slamming gates — then whines in startled awe sensing the PC's chest scar as *"silence"*!
- **Signature 5-Ball Veteran-Swap Animation (Ch1):** Seeing `0` seals, Kaito recalls his five veteran heavyweights (`Machamp, Conkeldurr, Hawlucha, Mienshao, Breloom`) and clips five fresh Poké Balls forward for his rookie dojo squad — while veteran **`Sawk`** snaps its black belt (*Sturdy*) and refuses to leave the ring!
- **EXACT LOCKED Gym 1 Team (Cap 20, 100% neutral into Grass/Fire/Water):**
  `Tyrogue (17)` · `Mankey (17)` · `Riolu (18)` · `Pawmo (18, Iron Fist)` · `Combusken (19, Speed Boost)` · **Ace: `Sawk (20, Sturdy)`**.
- **180-Hour Festival Quarterfinal Payoff (Ch20, Lv 95):** No Veteran-Swap — all six titans unleashed: `Machamp (95)` · `Conkeldurr (95)` · `Hawlucha (95)` · `Mienshao (95)` · `Sawk (95, Sturdy)` · **Ace: `Mega Lucario (95)`** *(evolved directly from his Gym 1 Riolu!)*.
- **Kaito's Proving Dojos (Regional EV-Training Halls):** After returning his Wardguard Captain's cord following AF 285 Marrowgate and declining Valen's council seat, Kaito spent his pension founding open-door cedar proving halls across Velmora's 8 regions (each marked by cedar doors — never iron latches — and a regional chronicle plaque whose Marrowgate reflection unlocks after Ch13's Tribunal, `V134 >= 8`).

### 2. Dorian Pell — Normal — `LEADER_DORIAN` — Cap `30` *(Spotlight Seal)*
- **Venue & Field:** **Saltmere Playhouse (Elowen)** · `:GRAND_STAGE`.
- **Age 56.** Velvet-coated former matinee idol with a silver-topped cane and booming laugh; conducts Saltmere's weekly ceremonial booing of Queen Maelis's tax barges.
- **Secret & Arc:** Stages the Accord's official Prismfall pageant knowing it is propaganda — and owns the last surviving copy of Ansel Crewe's banned play ***The Gilded King*** (AF 52). Slips you Act I / Prologue after the Mourner hijacks the pageant (Ch2), gifts Eevee *"Understudy"*, and defies Meridian censorship in Ch20 by staging the uncensored play on the Night of Masques with **Celestine** (who cannot lie) as Princess Maren!
- **EXACT LOCKED Gym 2 Greatest Showman Team (Cap 30):**
  `Smeargle (27)` *(set painter)* · `Chatot (28)` *(diva)* · `Hisuian Zorua (28)` *(phantom understudy)* · `Ditto (28)` *(body double)* · `Kecleon (29)` *(quick-change artist)* · **Ace: `Meloetta (30, Relic Song)`** *(wandering muse who chose his playhouse because she loved his music; Aria ↔ Pirouette)*.

### 3. Tamsin Loom — Bug — `LEADER_TAMSIN` — Cap `35` *(Loom Seal)*
- **Venue & Field:** **Briarwick Loomhouse (Elowen)** · `:SILKWOOD` *(Double Battle)*.
- **Age 19.** Ink-stained fingers, measuring tape around her neck, late grandmother's moth-wing shawl; anxious perfectionist who turns fierce when her weavers are threatened.
- **Secret & Traveling Arc:** Secretly signed a Meridian Lattice contract to save bankrupt Briarwick, unwittingly drawing the Glasswood Bleed into the silk-moth groves (Glass-Struck Vespiquen boss, Ch3). **Joins PC + Juno's traveling crew** through Ebbmouth and Lumen City (Ch4–6), where her blunt zero-glamour honesty sparks her slow-burn romance with **Rook Calder**! Returns to Briarwick braver, backs Juno's Greenward bloc (Ch10), and catches falling arena crystal with Galvantula nets in Ch21.
- **Locked Gym 3 Double-Battle Team (Cap 35):** `Ribombee (32)` + `Masquerain (32)` · `Araquanid (33)` + `Galvantula (33)` · `Scyther (34)` + **Ace: `Leavanny (35)`**.

### 4. Marisol Reyes — Water — `LEADER_MARISOL` — Cap `40` *(Tide Seal)*
- **Venue & Field:** **Ebbmouth Harbor (Isenmar)** · `:WATER_SURFACE`.
- **Age 34.** Broad-shouldered elected dock-Warden with rolled sleeves, union pin, and foghorn laugh. Caught between Meridian's paychecks, the stuttering River Ebb, Thane Eirik's taxes, and protecting her 19-year-old Hollow brother **Teo**.
- **Arc:** Introduces Teo & **Wenlow** in Ch4; leads the Ebbmouth dock strike in Act III; shares Cragholm/Underveil camp in Act IV; commands Isenmar's fleet on the Glass Dunes & evacuates Crownhaven citizens in Ch21.
- **Locked Gym 4 Team (Cap 40):** `Pelipper (37)` · `Lanturn (37)` · `Gastrodon (38)` · `Floatzel (38)` · `Palafin / Poliwrath (39)` · **Ace: `Gyarados (40)`** *(raised from a laughed-at Magikarp)*.

### 5. Rook Calder — Electric — `LEADER_ROOK` — Cap `44` *(Volt Seal)*
- **Venue & Field:** **Darkened Lumen City (Zenith)** · `:NEON_GRID` *(emergency half-light, Act II Opener Ch6 — AFTER the Ch5 Shatter!)*.
- **Age 20.** Bleached undercut, holo-jacket, prankster **Rotom** camera-drone. Lumen's livestreaming celebrity Warden whose world collapses when Dex is crystallized in Ch5 (*"...Turn it off. Rotom. Turn it off."*).
- **Secret & Traveling Arc:** Never held the Zap Plate — Meridian paid his family's debts and locked it inside Spire Vault. In Ch6 he feeds Dex's loyal Yamper at 3 a.m., heals his traumatized Rotom without cameras, hands his holo-visor to **Tamsin**, pulls on a plain hooded jacket, and **joins your traveling crew** across Ossaria, Nadir, and Ashkaar! In Ch16 he infiltrates Cogsworth with you to free Zekrom, and in Ch21 cuts Lumen's power grid from the Arbiter Engine (*"First time Lumen's been dark in ten years. Kinda pretty."*).
- **Locked Gym 5 Team (Cap 44):** `Kilowattrel (41)` · `Pawmot (42)` · `Heliolisk (42)` · `Luxray (43)` · `Toxtricity (43, Amped)` · **Ace: `Rotom-Wash / Rotom-Heat (44)`**.

### 6. Sahar Ostrand — Ground — `LEADER_SAHAR` — Cap `48` *(Dune Seal)*
- **Venue & Field:** **Duneholt (Ossaria)** · `:DESERT`.
- **Age 58.** Dry-humored archaeologist-Warden in a sand-colored keffiyeh and wire spectacles; runs Duneholt's **Fossil Dig Lab**.
- **Secret & Arc:** Sealed the Aurel **Unown** murals beneath Duneholt ten years ago on Valen's order — watches in awe as living Unown rearrange themselves around your Legend shard (Ch7), hands you the *Duneholt Rubbing*, reads Groudon's ancient glyphs in the Undersands (Ch14), and guides the dive into Drowned Aurelia (Ch17).
- **Locked Gym 6 Team (Cap 48):** `Hippowdon (45)` · `Runerigus (46)` · `Sandaconda (46)` · `Krookodile (47)` · `Flygon (47)` · **Ace: `Claydol (48)`**.

### 7. Corvin Mott — Poison — `LEADER_CORVIN` — Cap `52` *(Vial Seal)*
- **Venue & Field:** **Mirefen Infirmary / Quiet Ward (Nadir)** · `:CORROSIVE_MIRE` *(Double Battle)*.
- **Age 41.** Gaunt apothecary-Warden in oilcloth coat and plague-doctor half-mask; sardonic, wickedly funny, exhausted from tending forty Fixing humans and their loyal Pokémon.
- **Secret & Found-Family Arc:** Treated the Mourner's Zap-burned left palm on Lumen night (where Juno spots Rowan's lilies in his ledger, Ch8). Fiercely devoted father-figure to apprentice **Wenlow**, whose death in Ch16's Sump Raid breaks Corvin's cynical armor open forever. Runs Cragholm's mobile field ward (Ch14), helps shatter Pecharunt's Sweetrot (Ch18), and privately treats dying Valen in Act V.
- **Locked Gym 7 Double-Battle Team (Cap 52):** `Amoonguss (49)` + `Crobat (49)` · `Glimmora (50)` + `Drapion (50)` · `Galarian Slowking (51)` + **Ace: `Toxapex (52)`**.

### 8. Brann Holloway — Fire — `LEADER_BRANN` — Cap `56` *(Anvil Seal)*
- **Venue & Field:** **Cindervault Forge (Ashkaar)** · `:VOLCANIC`.
- **Age 63.** Giant, booming forge-master with braided beard and anvil hands; Valen's oldest friend, AF 280 Festival runner-up, and **"the Sovereign's Hand."**
- **Secret & Arc:** Defies Dominar Hrothgar's demand for **Reshiram's Light Stone** (Ch9A); reset the cracked Crown stone after AF 290 and forged Bastian's odd Prism Keystone Ring; shares an uneasy glance with Kaito at Ironreach (Ch9B); finally confesses Valen's dying crystal arm on the docks at the end of Act IV (Ch17).
- **Locked Gym 8 Team (Cap 56):** `Torkoal (53)` · `Arcanine (54)` · `Camerupt (54)` · `Ceruledge / Armarouge (55)` · `Magmortar (55)` · **Ace: `Coalossal (56)`**.

### 9. Juno Hale — Grass — `LEADER_JUNO` — Cap `60` *(Bloom Seal)*
- **Venue & Field:** **Verdance Heartgarden (Elowen)** · `:FLOWER_GARDEN`. *(See §3 Rivals for full profile and locked 6-mon team!)*

### 10. Anja Sorrel — Ice — `LEADER_ANJA` — Cap `64` *(Rime Seal)*
- **Venue & Field:** **Rimeholt Frozen Lake (Isenmar)** · `:FROZEN_LAKE`.
- **Age 46.** Blunt, dry-witted matriarch in Mamoswine-hide coat; younger sister of **Thane Eirik Sorrel**.
- **Secret & Arc:** Leading pro-Meridian Warden because heating Lattices kept Rimeholt's children warm; suppressed cracking-ice telemetry out of loyalty until Meridian's overdraw splits Lake Rime and wakes **Kyogre** (Ch11). Leads refugees to Cragholm (Ch14), risks her life at the Skaldfast war front, and casts a crucial Conclave vote in Act V.
- **Locked Gym 10 Team (Cap 64):** `Walrein (61)` · `Froslass (62)` · `Weavile (62)` · `Avalugg (63)` · `Cetitan (63)` · **Ace: `Mamoswine (64)`**.

### 11. Odessa Gale — Flying — `LEADER_ODESSA` — Cap `68` *(Gale Seal)*
- **Venue & Field:** **Skyreach Gale Post (Zenith)** · `:STORMFRONT` *(Double Battle)*.
- **Age 27.** Aviator goggles, eyebrow scar, reckless grin; Captain of the Corviknight/Noivern courier guild.
- **Secret & Relationships:** Smuggles refugees through the Stormfront; keeps the Dead-Letter Archive holding Morwen's letters to Ines; razor-sharp ex-lover and covert smuggling partner of **Nyx Calloway**. Broadcasts the **Larch Papers** from Stormwatch Spire (Ch12), evacuates Larch into Antumbra, flies you across Ossaria's siege lines, and airlifts Crownhaven citizens during Ch21's hijack.
- **Locked Gym 11 Double-Battle Team (Cap 68):** `Pelipper (65)` + `Kilowattrel (65)` · `Swanna (66)` + `Skarmory (66)` · `Noivern (67)` + **Ace: `Corviknight (68)`**.

### 12. Ilsa Marr — Psychic — `LEADER_ILSA` — Cap `72` *(Lucid Seal)*
- **Venue & Field:** **Lucent Athenaeum (Antumbra)** · `:MINDSCAPE`.
- **Age 31.** Provost of Lucent Athenaeum; silver-blonde hair pinned with a pencil, thick noise-cancelling earmuffs because she involuntarily reads loud surface emotions, guarded by her razor-sharp **Hatterene**.
- **Secret & Arc:** **Sovereign Valen's estranged daughter**, deeply resentful that he chose the Crown and mentored **Sigrun** over his own child. Guides you through your AF 290 Mindscape memory (Ch13), presides over Rowan's Tribunal, forges a fierce sisterhood with Sigrun backstage in Ch20, removes her earmuffs to reconcile with dying Valen (*"Little owl..."*), and broadcasts Arceus's voice across the Prism Arena in Ch21.
- **Locked Gym 12 Team (Cap 72):** `Bronzong (69)` · `Espeon (70)` · `Reuniclus (70)` · `Gardevoir / Gallade (71)` · `Indeedee / Slowking (71)` · **Ace: `Hatterene (72)`**.

### 13. Bastian Ore — Rock — `LEADER_BASTIAN` — Cap `76` *(Seam Seal)*
- **Venue & Field:** **Cragholm Deep Seams (Ossaria)** · `:CRYSTAL_CAVERN`.
- **Age 74.** Oldest Warden alive; stooped, miner's lamp, clay pipe, enormous hands, selectively half-deaf; guided by granddaughter **Pip Ore (14)**.
- **Secret & Arc:** Shelters Larch, Corvin's field ward, refugees, and Lantern Hollow in Cragholm's seams (Ch14); gives the first eyewitness testimony of young **Voss's** engineers rigging Valen's Crown in AF 290; gifts you Brann's **Prism Mega/Z-Ring** on Ring-Day. In *Homecoming*, passes peacefully *"with nothing in his keeping."*
- **Locked Gym 13 Team (Cap 76):** `Carbink (73)` · `Golem (74)` · `Rhyperior (74)` · `Garganacl (75)` *(purifying salt mirrors his sanctuary)* · `Gigalith (75)` · **Ace: `Mega Aerodactyl "Amber" (76)`**.

### 14. Ysolde Ashgrave — Ghost — `LEADER_YSOLDE` — Cap `80` *(Candle Seal)*
- **Venue & Field:** **Gravenmoor Hollow Cathedral (Antumbra)** · `:HOLLOW_CATHEDRAL`.
- **Age 37.** Layered black lace, veil, ever-lit lantern, quiet unbreakable warmth. **Morwen Vane's** apprentice, partner, and Kestrel's step-mother in all but name.
- **Secret & Arc:** Guarded the Ghost seat for ten lonely years to keep Valen's puppet out while holding Morwen's **Mismagius** and sealed letter until Kestrel could heal. Lights the Chandelure spirit-echo that reveals Morwen's AF 290 sacrifice (Ch15), helps seal Giratina's mirror rift, and offers Kestrel the Ghost seat in Post-Game.
- **Locked Gym 14 Team (Cap 80):** `Sableye (77)` · `Dusknoir (78)` · `Gengar (78)` · `Mimikyu / Froslass (79)` · `Mismagius (79)` · **Ace: `Chandelure (80)`**.

### 15. Magnus Strade — Steel — `LEADER_MAGNUS` — Cap `83` *(Gear Seal)*
- **Venue & Field:** **Cogsworth Foundry (Zenith)** · `:FACTORY`.
- **Age 52.** Grey waistcoat, pocket watch, self-engineered steel prosthetic left hand; Meridian board member whose utilitarian engineering code is his religion.
- **Secret & Arc:** Built the **Arbiter Engine's** core believing it was a Plate stabilizer. When you and Rook expose the Engine blueprints and free **Zekrom** (Ch16), your choice either exposes him to the Accord or appeals to his conscience — letting him sabotage the Engine's safety governor in Ch21 (*"No machine I built will kill a child."*).
- **Locked Gym 15 Team (Cap 83):** `Klinklang (80)` · `Excadrill (81)` · `Bisharp / Kingambit (81)` · `Corviknight / Scizor (82)` · `Magnezone (82)` · **Ace: `Mega Metagross (83)`**.

### 16. Nyx Calloway — Dark — `LEADER_NYX` — Cap `86` *(Umbra Seal)*
- **Venue & Field:** **Underveil / Drowned Aurelia (Nadir)** · `:NEW_MOON` *(Double Battle)*.
- **Age 33.** Silky, amused undercity queen of the Moon Market in velvet, smoke, and a crescent-moon earring; sharp ex-partner of **Odessa Gale**.
- **Secret & Arc:** Her house descends from Princess Maren's Royal Guard sworn to keep Drowned Aurelia sealed — and two years ago she sold Voss the key. After the Sump Raid (Ch17), she counts the forty-one fallen, declares **Nadir independent of Zenith**, guides you down into Aurelia's Sun Court, and cuts Meridian's comms with Umbreon & Weavile in Ch21.
- **Locked Gym 16 Double-Battle Team (Cap 86):** `Weavile (83)` + `Honchkrow (83)` · `Grimmsnarl (84)` + `Umbreon (84)` · `Bisharp / Tyranitar (85)` + **Ace: `Zoroark (86)`**.

### 17. Celestine Aubade — Fairy — `LEADER_CELESTINE` — Cap `88` *(Oath Seal)*
- **Venue & Field:** **Gloaming Duskwood (Elowen)** · `:FAIRY_TALE` *(Double Battle)*.
- **Looks 20, is 61.** Barefoot in moth-silk twilight robes with dusk-blooming flowers; bound by Gloaming's oath so **she cannot lie** (*"I can, however, phrase."*).
- **Secret & Arc:** Guards the suppressed **Hymn of Return** beneath the Great Tree; her **Mimikyu** (holding **Mimikium Z**) mirrors Velmora wearing Arceus's Plates as a borrowed costume. Voices Princess Maren in Dorian's uncensored Night of Masques play (Ch20), sings the Hymn as Arceus's chains break (Ch21), and sees her first true night sky in sixty years in *Homecoming*.
- **Locked Gym 17 Double-Battle Team (Cap 88):** `Grimmsnarl (85)` + `Tinkaton (85)` · `Gardevoir (86)` + `Togekiss (86)` · `Mimikyu (87, Mimikium Z)` + **Ace: `Sylveon (88)`**.

### 18. Sigrun Ashfall — Dragon — `LEADER_SIGRUN` — Cap `90` *(Drake Seal — Unlocks Cap `95`!)*
- **Venue & Field:** **Wyrmrest Citadel (Ashkaar)** · `:DRAGON_DEN`.
- **Age 29.** Burn-scarred left cheek, braided crown of red hair, lacquered dragonhide; **Dominar Hrothgar's** estranged daughter and **Valen's** chosen protégé.
- **Secret & Arc:** Knew Valen planned to crown the PC and felt shameful *relief* that the dying Crown wouldn't be hers. Defies her father in Ch19, wakes **Reshiram** with you at Wyrmscar Rift, flies you into the **Battle of the Glass Dunes**, forges a fierce sisterhood with **Ilsa** at Crownhaven (Ch20), and holds the skies over the Prism Arena with her dragon wing in Ch21.
- **Locked Gym 18 Team (Cap 90):** `Flygon (87)` · `Dragapult (88)` · `Haxorus (88)` · `Kommo-o (89)` · `Goodra / Baxcalibur (89)` · **Ace: `Mega Salamence (90)`** *(famously sits on travelers she likes and demands flatbread)*.

---

## 7. KEY SUPPORTING CAST, RULERS & HISTORICAL FIGURES

### Supporting Characters
- **Dex (12) & His Yamper:** Loud, lovable Lowlight Fizzbolt-soda seller befriended in Ch5; crystallized mid-sentence during the Lowlight Shatter while his little **Yamper** curls tightly against his glass shoes (fed secretly by Rook at 3 a.m. in Ch6). Wakes in *Homecoming* finishing his sentence as Yamper tackles him in tears!
- **Hesper Vane (78):** Kestrel's sharp-tongued grandmother keeping Ferrow's Landing lighthouse; gives Kestrel Morwen's child **Honedge** (Ch4); visits Morwen's grave in Post-Game.
- **Teo Reyes (19):** Marisol's Hollow brother & **Wenlow's** childhood dock-friend (`HOLLOW_TEO`). Your Ch4 Ebbmouth choice shapes whether he turns against Sable at Ironreach (Ch9B) and survives to organize the Lantern Hollow.
- **Mara "Thistle" Thistlewood (40):** Hollow Pallbearer (`HOLLOW_THISTLE`), ex-Briarwick weaver from Fixed village Lowmarsh; cuts Saltmere's theatre ropes (Ch2) and Briarwick's Lattice lines (Ch3); joins the Lantern Hollow in Act IV.
- **Sabine Kroll / "Sable" (35):** Meridian Special Accounts chief (`HOLLOW_SABLE` → `MERIDIAN_KROLL`); smooth, cheerful saboteur behind the Lumen Shatter, Ironreach Splitter, and Skyreach relay collapse.
- **Dr. Percival Quent (44):** Meridian Head of R&D (`MERIDIAN_QUENT`); Larch's giggly, amoral former protégé running the Arbiter Engine and **Project NULL** (`Type: Null / Silvally`).
- **Commander Helene Marchetti (50):** Meridian Security Directorate chief (`MERIDIAN_MARCHETTI`); ex-Wardguard officer commanding Synchro-Collared **Mega Houndoom, Bastiodon, & Magnezone** squads. Can be swayed with Kroll's Splitter proof in Ch14 to stand down in Ch21.
- **Chancellor Ambrose Hollis (61):** Smooth Accord bureaucrat quietly on Meridian's payroll; passes the Mandate and awards Voss Festival security.
- **Elin Ashby (Fixed, AF 288):** Rowan's wife & Juno's aunt, the Bride Tree of Verdance; wakes in *Homecoming*.
- **Morwen Vane (d. AF 296) & Ines (d. AF 299):** Best friends from the Prism Choir; Morwen shielded five-year-old PC at AF 290 and took public disgrace so Ines could smuggle PC abroad and wilt in quiet exile to keep them safe.
- **Hierophant Maud Ellery (68):** Devout head of the Prism Choir who discovers her lifelong liturgy is only half a song.
- **Pip Ore (14):** Bastian's fast-talking lamp-runner granddaughter who guides you through Cragholm's deep seams.
- **Vesper Lindqvist (24) & The Eevee Octave:** Eight Glassfall orphans raised by the Prism Choir — **Lyra** (`Leafeon`, Elowen), **Aria** (`Vaporeon`, Isenmar), **Cadence** (`Jolteon`, Zenith), **Sona** (`Espeon`, Ossaria), **Noct** (`Umbreon`, Nadir), **Forte** (`Flareon`, Ashkaar), **Lento** (`Glaceon`, Antumbra), and **Carol** (`Sylveon`, Crownhaven) — culminating in Vesper's Cap-100 Eevium Z Gauntlet.

### Kingdom Rulers & Envoys
- **Queen Maelis Thorne (82) & Prince Caedmon (34) of Elowen:** Cunning fairy-tale monarch in Briar Keep and her smiling, Meridian-aligned heir.
- **Thane Eirik Sorrel (52) of Isenmar:** Anja's proud older brother drowning in heating debt; leads Isenmar's Ice/Sea Leviathan host into war after the Thaw.
- **Dominar Hrothgar Ashfall (64) of Ashkaar:** Sigrun's fierce Dragon-Lord father riding a scarred `Hydreigon / Salamence`; demands Reshiram's Light Stone and leads Ashkaar's wings onto Ossaria's dunes.
- **Prince-Elector Idris Kassan (45) of Ossaria:** Charming, venal ruler who sells Duneholt's aquifer and leases western dunes to both warring armies at once.
- **Archseer Imre Dask (60s) of Antumbra:** Mirror-speaking head of the Veiled Synod in the Palace of Glass.
- **Councillor Renata Sallow (Zenith) & Mother Gutter (Nadir):** Voss's old-money airship rival on the Zenith Council, and Nadir's ancient Sump Baron defending Underveil's main stair beside her colossal **Muk**.
- **Envoy Delphine Okoro (Concert of Regions):** Attends the Festival to decide between lifting Velmora's quarantine or permanent **Severance**.

### Historical Figures & Optional Post-Game Cameos
- **King Aurelius Aurel ("The Gilded King", d. AF 0):** Architect of the Gilded Chain and Voss's ancestor.
- **Princess / Sovereign Maren Ilse (AF −19 – 61):** Aurelius's daughter who founded the Accord and wrote the Hymn of Return.
- **Ansel Crewe (executed AF 52):** Playwright of *The Gilded King*.
- **Optional Sister-Game Cameos (Post-Game Only via Giratina's Hairline Glass Rifts):** `Garret`, `Shelly`, `Amaria & Titania`, `Shiv`, `Lin`, `Nova`, and `Zara` — strictly optional sidequests, never replacing canon Festival delegates (`design/CAMEOS.md`).
