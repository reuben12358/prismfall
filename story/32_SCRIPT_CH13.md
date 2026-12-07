# Script: Chapter 13 — "The Mirror, The Trial & The Fault" (Glass Road, Antumbra, Lucent Athenaeum, Mindscape, Gym 12 Ilsa Marr, Rowan's Tribunal, Kaito's Marrowgate Revelation & The Fault)

> **Final playable script** for Chapter 13 (**Act III Climax — Fault Lines**, 2026-12-07 Story Reboot).
> **Scope:** **The Glass Road** (`740` Conductors' Causeway, `741` Wired Wood, `750/751` Verdigris, `602/603/756` Crown Road & Kingsmead Scar, `752` Looking-Glass Wood, `753/754` Glassmere, `742` Mirror Mere), **Antumbra** (`743` Antumbra Threshold `:INVERSE`, `755` Widdershins Walk, **Lucent** `340–345` & Athenaeum), **The Mindscape** (`MIND-1`, AF 290 Memory Recovery & Authored PC Speech #1), **Lucent Gym** (`350–354, 356` — **Gym 12 Ilsa Marr**, `:MINDSCAPE`), **Glass Court Tribunal** (Rowan's Trial, **Sabine Kroll Exposed as Sable**, **Kaito Ren's 80-Hour Marrowgate Revelation**, **The Fault** draining the Sump to expose **Drowned Aurelia**!), and optional **Shattered Sky** (`748`, first Zygarde Core).
> **Player Level Cap:** **`72`** (unlocks **`76`** upon earning **Badge 12 — Lucid Seal**). **Standard Story Mode ONLY.** Every major trainer fields **6 Pokémon**.
> **Past-Cap Law (Act III):** **Exposed Sabine Kroll (`MERIDIAN_KROLL`)** strikes in the Glass Court at **Past-Cap `Lv 74–76` vs. Cap `72`!**
> **100% Pokémon-World Soul:** Pure Pokémon-native stakes — Kroll fights with a Synchro-Collared strike team & escapes via `Smokescreen`; The Fault erupts from Meridian test-firing the **Arbiter Engine** beneath Cogsworth; every reflection carries **Giratina's** six-winged shadow!
> **Sources:** `03_ACT_III_FAULT_LINES.md`, `06_ACT_III.md`, `09_MYSTERIES_FORESHADOWING.md`, `10_CHOICES_ENDINGS.md` (`:ch13_remember`, `:ch13_rowan_testimony`, `:kaito_marrowgate` / `:ch13_kaito`, `:ch13_fault`, `GO_LOOKING_BACK`, silent `:ruin_seed_tribunal`), `13_CUTSCENES.md` (`MIND-1`), `14_WAR_AND_BLESSING.md`, `15_COMEDY.md` (Ch13 `"Thinking Loudly"`, Strict No-Jokes Zone through Mindscape & Tribunal/Fault), `16_SIDEQUESTS_AND_BONDS.md` (`AN_OCTAVE_STILL_WATER`, `AN_OTHER_HALF`, `AN_STUDENT`, `AN_ECHO_HALL`, `AN_SHADOWS_UP`, `AN_UMBRELLA`, `CB_ILSA_1`, `PD_HATTERENE_QUIET`).

## Conventions
- **Portrait Cast:** Ilsa, Juno, Rowan, Kaito, Valen, Kroll (unmasked Sable), Marchetti, Celestine, Voss (screen), Rook (video log via Calla), Wick (1-portrait), Dask (1-portrait), and **PC (`\pf[PLAYER,…]` — Authored PC Speech #1 in the Mindscape!)**.
- **Plain `[name: X]`:** Child-PC (5 yrs), Child-Kestrel (6 yrs), Ines (Choir voice), Hierophant Ellery, Vesper (Eevee Octave Meeting 2/3), Clerk of the Court, Kings' Observers, Jailer, Paddock Keeper, Gate Scholar, route/town NPCs.
- **Gym Call:** `Prismfall.gym_battle(pfm_gym(:LEADER_ILSA), double: false)` (Single Battle, `:MINDSCAPE`, Cap `72`).
- **Counter:** `V134` (`CH13_STEP`): `0` Glass Road · `1` Kingsmead Glassfall Scar · `2` Mirror Mere & Dask · `3` Antumbra Threshold (`S134`, `GO_LOOKING_BACK`) · `4` Lucent & `"Thinking Loudly"` · `5` Mindscape AF 290 (`S135`, `:ch13_remember`) · `6` Gym 12 Ilsa Marr won (`Lucid Seal`, Cap `76`) · `7` Cloister `"Veil"` & Vesper · `8` Glass Court Tribunal: Rowan, Kroll Unmasked, Kaito's Marrowgate Revelation (`S136`) · `9` The Fault & Flooded Undercroft (`S137`, `:ch13_fault`) · `10` Dawn Secret Articles (**END OF ACT III**, `V101 = 4`, `V102 = 14`).

---

# CHAPTER 13 — "The Mirror, The Trial & The Fault"

**Chapter start:** `V101 = 3`, `V102 = 13`, `V134 = 0`.
`CHAPTER CARD: Chapter 13, "The Mirror, The Trial & The Fault".`

## Maps 740–756 — The Glass Road, Kingsmead Scar & Looking-Glass Wood (`V134 == 0 → 1`)
```
(Map 741 Wired Wood & Map 750/751 Verdigris — copper-bark trees grown around old Lattice pylons.)
[name: Retired Lineman] Larch on the screens? I worked her AF 281 line — she brought us all cake!
(Wardens' Circular at 751 PC: Juno — "TRIBUNAL IN FIVE DAYS. WRITTEN MY SPEECH ELEVEN TIMES." / Kaito — "Stop at ten.")

(Map 756 — Kingsmead. High up Crownhaven's white outer wall glitters a frozen glass smudge.)
[name: Paddock Keeper] The Glassfall Scar. AF 290. Forty citizens frozen up on the wall-walk.
(Beneath your collar, your colorless star-shaped chest scar aches like a freshly pressed bruise!)
[name: Paddock Keeper] Folks say the Glass Veil sits paper-thin beneath that scar.
V134 = 1.
```
*(Maps `752–754` Looking-Glass Wood & Glassmere hook **`AN_OCTAVE_STILL_WATER`** [Eevee Octave — Lento on Mirror Mere's frozen cove]!)*

## Maps 742–743 — Mirror Mere & Antumbra Threshold (`:INVERSE`) → **`GO_LOOKING_BACK`** (`V134 == 1 → 3`)
```
(Map 742 — Mirror Mere. Perfectly still glass water reflecting an upside-down white city that does not exist on the real shore! Heterochromatic Archseer Imre Dask waits with a lantern.)
[portrait: DASK, neutral] Welcome, behind. Behind, welcome. Provost Marr sent for you.
[name: Dask] The Glass grows thin this year. Something on your side pulls; ours pulls back.
[name: Dask] One rule only: NEVER look back through the Glass once you step out.
[name: Dask] Not for a voice. Not for a name. Once you're behind, you're behind.
V134 = 2.
```
```
(Map 743 — Antumbra Threshold `:INVERSE`. Rivers climb uphill; type matchups invert; and at the edge of EVERY puddle and brass signpost watches a silent six-winged black shadow — Giratina gazing silently through mirrors from the Distortion World — gone whenever you look straight at it!)
(Two-thirds across, an exact, breathless voice rings out behind you from the shore you left:)
JUNO (off): \PN! Wait for me! I came the long way — please turn around!
[portrait: DASK, neutral] *(ahead, never turning)* Behind, welcome.
Script: Prismfall.checkpoint
> Look back toward the voice.
  > Dask warned you twice. Look back through the Glass?
    > Look back.
      (The shore stands empty. In the water beneath your boots, your reflection walks away wearing your face — and your own feet obey backwards.)
      Script: Prismfall.game_over(:GO_LOOKING_BACK)
      # Epitaph: "You looked back. Now you're the reflection, and something else wears your face."
    > No.
> Keep walking forward without turning.
(The voice cuts dead mid-syllable. Solid ground returns beneath white colonnades.)
Switch S134 CH13_ANTUMBRA_ENTERED = ON. V134 = 3.
```

## Map 755 Widdershins Walk → Lucent (`340–345`, `:MINDSCAPE`) (`V134 == 3 → 4`)
```
(Lucent rises beneath its upside-down twin city, the Speculum, suspended cleanly in the clouds. Tribunal crowds pack the squares; hawkers sell "ROWAN: MONSTER OR MARTYR?" pamphlets — both covers wrap the exact same text.)
```
*(Lucent sidequests hooked across `340–345`: `AN_OTHER_HALF`, `AN_STUDENT`, `AN_ECHO_HALL`, `AN_SHADOWS_UP`, `AN_UMBRELLA`, **`CB_ILSA_1`**, and **`PD_HATTERENE_QUIET`** [soothing a panicked wild Hatterene driven frantic by the Tribunal square's loud emotional storm]!)*

### Map 344 — Great Reading Hall: Comedy Scene Ch13 **"Thinking Loudly"** (`V134 == 3 → 4`)
```
(Towering stacks reach into clouds. At the center desk sits Provost Ilsa Marr in thick padded earmuffs guarding her mind from involuntary telepathy, flanked by her razor-sharp Hatterene — Pokédex: senses loud emotions thirty miles away and silences them violently!)
[portrait: ILSA, deadpan] You're thinking very loudly. Please stop.
> (Think about nothing)
  [portrait: ILSA, neutral] Worse. Now it's a resonant hum.
> (Think about Larch's kelp tea)
  [portrait: ILSA, shocked] [emote: exclaim] Oh, that's vile! Who does that to innocent seaweed?!
> (Think about Kestrel buying four smoked eels)
  [portrait: ILSA, happy] ...Pfft.
  [portrait: ILSA, deadpan] I did not laugh. Provosts do not laugh. You imagined it, loudly.
[portrait: ILSA, neutral] Ilsa Marr, Mind Warden. Before we test you in my gym — sit still.
[portrait: ILSA, sad] Someone sealed a memory inside you long ago using a Ghost-type's veil.
[name: Ilsa] I can hear the seam humming. Let me open it before tomorrow's Tribunal.
V134 = 4.
```

---

## THE MINDSCAPE (`MIND-1`, AF 290 Memory Recovery · Authored PC Speech #1) *(STRICT NO-JOKES ZONE! `V134 == 4 → 5`)*
```
(Ilsa's Hatterene gently parts a shimmering lilac veil. Script: Prismfall.checkpoint.)
(Golden bells ring over sun-bright Crownhaven Basilica, AF 290! On the chapel steps sits five-year-old YOU holding a Choir ribbon — laughing beside SIX-YEAR-OLD KESTREL VANE! You were toddler friends!)
(Five-year-old you looks straight up at your fifteen-year-old self without surprise.)
CHILD-PC: Mum's singing up in the loft. Do you want to see the light? It's going to hurt.
```
**CHOICE `:ch13_remember` *(Authored PC Speech #1 — First Spoken PC Line in Prismfall!)***
```
> "Show me." (show)
  Script: pf_choose(:ch13_remember, :show)
  [portrait: PLAYER, neutral] Show me.
  CHILD-PC: Okay. Hold my hand — not too tight.
> "I'm scared too." (scared)
  Script: pf_choose(:ch13_remember, :scared)
  [portrait: PLAYER, sad] I'm scared too.
  CHILD-PC: *(taking your hand gently)* I know. That's why I waited for you.
> "...Not yet." (not_yet)
  Script: pf_choose(:ch13_remember, :not_yet)
  [portrait: PLAYER, sad] ...Not yet.
  CHILD-PC: Okay. I'll keep holding it — just don't leave me waiting too long.
```
```
[if choice(:ch13_remember) != :not_yet]
  (Inside the Basilica: your mother Ines sings in the Prism Choir loft. Below stands younger Sovereign Valen beneath the blazing 18-color Crown. Hidden behind the velvet loft curtain hum brass sunburst Meridian collector-machines watched by a young, eager Aurelian Voss!)
  (SE: A shattering glass bell! The Crown's colorless keystone CRACKS — firing a blazing star-splinter straight into five-year-old your chest!)
  (Forty citizens freeze into glass! Veiled Ghost Warden Morwen Vane dives straight over five-year-old you behind her golden Aegislash King's Shield as Valen cries: "Find the child!")
  MORWEN (to weeping Ines): Take them to Edda's boat at midnight! I'll carry the name — GO!
  (Captain Edda Morrow's strong arms lift you toward the dark pier while Morwen's Mismagius draws a soft violet curtain cleanly across your eyes!)
Switch S135 CH13_MINDSCAPE_DONE = ON. V134 = 5.
(Snap back to Lucent's Reading Hall. Ilsa sits pale on the floor clutching her earmuffs.)
[portrait: ILSA, sad] ...The man in white was my father.
[name: Ilsa] I read it out of his head at my mother's funeral ten years ago.
[portrait: ILSA, angry] He chose that Crown — and mentored Sigrun Ashfall — over his own child!
[portrait: ILSA, neutral] *(putting her earmuffs back on)* Now step into my arena. Show me your mind holds steady!
```

---

## Maps 350–354 (356) — Lucent Gym (**Gym 12 — Warden Ilsa Marr**, `:MINDSCAPE`, Cap `72`) (`V134 == 5 → 6`)
*(Streamlined 3-room mirror-honesty puzzle `350–352` → Arena `354`; Mastery `356` optional.)*
```
(Map 354 — Mirror-walled circular chamber reshaping itself softly into blurred glimpses of Crownhaven's Basilica.)
[portrait: ILSA, neutral] Truth is a sharp edge. I kept mine sheathed for ten years.
[name: Ilsa] Don't mistake restraint for mercy. Show me how quietly you can stand!
```
```
BATTLE: LEADER_ILSA "Warden Ilsa" (Single Battle — Cap 72 — LOCKED 6-MON MIND-KEEP TEAM)
  Bronzong (69) · Espeon (70) · Reuniclus (70) · Gardevoir (71) · Slowking (71) · Ace: Hatterene (72)
Field: :MINDSCAPE (shifts toward Inverse resonance!).
Ace Line (sending out Hatterene "Hush"):
  [portrait: ILSA, neutral] Hush — silence the noise!
LoseText: "...Quiet, for once. I actually liked your thoughts."
```
```
(WIN:)
[portrait: ILSA, neutral] Clear mind. Take the Lucid Seal — Lucent honors honesty.
(Received: LUCID SEAL — Badge 12! Player Level Cap raised to 76!)
(Received: TM29 Psychic!)
[name: Ilsa] Rest tonight. Tomorrow my father opens Rowan Ashby's public Tribunal.
V134 = 6.
```

## Athenaeum Cloister Garden — **"Veil"** (`V134 == 6 → 7`)
*(Evening before the Tribunal: Vesper's Eevee Octave Meeting 2/3 & optional spar in the east walk; if carrying `WICK'S LETTER` from Ch10, hand it to the undercroft jailer!)*
```
(By a moonlit reflecting pool sits Juno in her Warden's sash, blossom veil trailing the water.)
[portrait: JUNO, sad] He's chained under this building, and I've written my speech eleven times.
(Her veil shivers — out peeks a gentle wild Ralts, tiny red horn pulsing softly!)
[portrait: JUNO, shocked] Oh! You followed me since the Threshold? Ralts sense fear... and you came CLOSER?
[portrait: JUNO, happy] Then you're Veil! Maybe you can teach Rowan's ring — and me — to be brave.
V134 = 7.
```

---

## ACT III CLIMAX — **ROWAN'S TRIBUNAL, KROLL UNMASKED, KAITO'S CONFESSION & THE FAULT!**
*(STRICT NO-JOKES ZONE from first gavel to dawn! `V134 == 7 → 9`)*

### The Glass Court — Rowan's Testimony (`V134 == 7 → 8`)
```
(Clear glass dome beneath the upside-down Speculum. Valen presides in white with his grey left glove beside Ilsa. Wardens' row: Juno with Ralts "Veil", Kaito Ren in hand-wraps, Celestine, others. Kings' gallery: Isenmar's and Ashkaar's chairs sit glaringly EMPTY [war couriers interrupt twice!]; Ossaria's sits full. Hierophant Ellery leads white-robed Choir witnesses. Chained in the dock stands gaunt Rowan Ashby.)
Variable V113 ROWAN_STATUS = 2.
[portrait: CELESTINE, happy] *(declining the witness oath)* I can't lie anyway; rude to pretend.
[portrait: ROWAN, neutral] I wanted to pull the nails. I was wrong about how. Not wrong about why.
[if WICK'S LETTER delivered]
  [portrait: ROWAN, sad] *(quietly)* Tell Brother Wick I read his note. Tell him twice.
```
**CHOICE `:ch13_rowan_testimony`** *(Clerk calls the Unimprinted Witness)*
```
> Plead for mercy — tell how he shielded Nell and Juno from the Bleed. (mercy)
  Script: pf_choose(:ch13_rowan_testimony, :mercy)
  [portrait: VALEN, neutral] House arrest in Verdance, under Warden Hale's keeping. Sealed tonight.
  (+3 Rowan, +3 Juno! Opens Rowan's Ch20 Festival return!)
> Condemn Rowan for Saltmere and Ironreach. (condemn)
  Script: pf_choose(:ch13_rowan_testimony, :condemn)
  [portrait: VALEN, neutral] The Pale Gaol for life. *(Juno rises silently and walks out of the court.)*
> Refuse to testify. (refuse)
  Script: pf_choose(:ch13_rowan_testimony, :refuse)
  [portrait: VALEN, neutral] Silence noted. Sentence sealed at evening session.
```

### **Sable Unmasked as Sabine Kroll!** (`Past-Cap Boss Lv 74–76`!)
```
(You step to the evidence rail and lay down the Stormwatch SPLITTER CASING alongside Larch's telemetry — and if taken at Ironreach, Sable's Meridian COMM-DEVICE! Suddenly a Gale Post courier bursts through the gallery doors handing Ilsa a shimmering Rotom data-chip: ROOK'S LEAKED SPIRE FOOTAGE, smuggled straight out of Meridian Spire via Calla Wren!)
SCREEN (Rook's footage plays crisp across the Glass Court wall — Special Accounts Chief Sabine Kroll signing out identical Plate Splitters before Lumen, Ironreach, and Skyreach!):
(Ilsa strips off her earmuffs. Dead winter silence drops over the court.)
[portrait: ILSA, angry] Sable is Sabine Kroll — Meridian Special Accounts!
[name: Ilsa] Lumen, Ironreach, and Skyreach were Aurelian Voss's false flags!
(In row three of the gallery, a woman in a grey hat rises slowly and laughs aloud!)
[portrait: KROLL, smug] Light for everyone, right? Honestly, Provost — zero sense of theater!
(She vaults the rail into the court well, snapping six crimson Synchro-Collared Poké Balls open!)
```
```
WARNING: PAST-CAP BOSS! Unmasked Sabine Kroll strikes at Lv 74–76 (Player Cap: 72)!
BATTLE: MERIDIAN_KROLL "Sabine Kroll" (Full 6-Mon Synchro-Collared Team — Past-Cap Lv 74–76!)
  Drapion (74) · Weavile (74) · Magnezone (74) · Krookodile (75) · Overqwil (75) · Ace: Mega Sharpedo (76)
Field: :MINDSCAPE (Lattice-glass wrist-band forces Mega Sharpedo's harsh shriek!).
Ace Line:
  [portrait: KROLL, angry] Let's see your precious Accord hold together after THIS!
LoseText: "Hah! Think you won? Wait till you hear what your saints buried!"
```

### **THE 80-HOUR DELAYED GUT-PUNCH — KAITO REN & MARROWGATE (`AF 285`)!**
```
(Defeated and ringed by Accord guards, Kroll spits a venomous laugh straight up at Sovereign Valen's chair — and hurls a black-sealed Accord dossier straight across the gallery floor!)
[portrait: KROLL, smug] Want dirty laundry, Velmora?! Ask Valen about MARROWGATE, AF 285!
[name: Kroll] Fifteen years ago a Bleed hit a border town — and Valen had the gates WELDED SHUT!
[name: Kroll] With living families still inside! Ask who the Wardguard Captain was who obeyed!
(Every eye snaps toward the Wardens' row. Every memory from eighty hours ago in Chapter 1 — Kaito's Riolu flinching at iron latches, his veteran Sawk keeping silent door-watch, his strained glare at Valen in Ironreach — locks together like iron!)
(Pale and trembling, your Day-1 Gym 1 mentor KAITO REN stands slowly and walks down to the witness rail.)
[portrait: KAITO, sad] Marrowgate. Fifteen years ago. My orders. My unit.
[name: Kaito] I sealed the gate. My partner could still feel them knocking.
(Total, horrified silence. Valen does not deny a single word — staring down at his gloved hand.)
(Kroll's Overqwil unleashes a blinding Smokescreen; glass shatters high in the dome as Kroll vanishes!)
(Accord clerks rush forward with binding writs as Kaito stands completely exposed at the rail!)
```
**MAJOR CHOICE `:kaito_marrowgate`** *(compatibility alias `:ch13_kaito`)*
```
> Step beside Kaito at the rail and urge him to testify in full! (testify)
  Script: pf_choose(:kaito_marrowgate, :testify); pf_choose(:ch13_kaito, :encourage)
  (You plant yourself shoulder-to-shoulder with your Gym 1 mentor in front of seven kingdoms!)
  [portrait: KAITO, neutral] ...Right. A fist is a promise. Don't make one you won't keep.
  [name: Kaito] *(to Valen)* Your seal. Your order. Put EVERY name in the record — starting with mine!
  (KAITO_TESTIFIED = ON! Valen's moral legitimacy shatters publicly; Kaito becomes the Wardens' fiercely redeemed conscience and opens his hand freely in Act V!)
> Grip Kaito's wrapped wrist and pull him out silently before they bind him! (protect)
  Script: pf_choose(:kaito_marrowgate, :protect); pf_choose(:ch13_kaito, :spare)
  [if choice(:ch13_rowan_testimony) == :condemn]
    Script: pfm_set(:ruin_seed_tribunal)   # Silent Act III Ruin-route seed (parked!)
  [portrait: KAITO, sad] ...Not today, kid?
  (He follows silently — lifting the unopened guilt back onto his shoulders; spares arrest, leaves the Accord split in bitter rumor!)
Switch S136 CH13_TRIBUNAL_DONE = ON. V134 = 8.
```
*(An hour later, Voss appears smoothly on every screen: `"Any rogue contractor acted alone — I have ordered a full inquiry!"` — Ticker: `MERIDIAN APPROVAL +4`.)*

---

### **THE FAULT** (`V134 == 8 → 9`, `S137`) — Meridian Test-Fires the Arbiter Engine!
```
(Evening session. Valen raises his seal to pronounce judgment — when water in every carafe shivers!)
(Deep beneath the continent erupts a colossal, discordant EIGHTEEN-NOTE roar as Meridian test-fires the secret Arbiter Engine beneath Cogsworth! Your chest scar blazes white-hot!)
SCREEN SHAKE (long)!
(The Glass Court's dome fractures into glittering rain! The central floor buckles straight into the flooded stone undercroft as black water surges chest-high!)
Script: Prismfall.checkpoint
(Across the rising pool: on the left, chained Rowan Ashby struggles at the sinking dock rail while Brother Wick shouts desperately from the far stair. On the right, the court's fallen brass orrery ring pins grey-faced Commander Marchetti beneath the waterline while her Manectric barks wildly!)
(You only have seconds to reach ONE!)
```
**MAJOR CHOICE `:ch13_fault`**
```
> Break Rowan's chain so Wick's crew can haul him clear! (rowan)
  Script: pf_choose(:ch13_fault, :rowan); Variable V113 ROWAN_STATUS = 3 (ROWAN_ALIVE)
  (Your Pokémon shatter the chain! Wick's faithful drag coughing Rowan onto the tunnel stair while Directorate troopers slowly haul maimed, stone-faced Marchetti free.)
  [portrait: ROWAN, neutral] *(before vanishing to reform the peaceful Lantern Hollow)*
  [name: Rowan] Ask the Drowned Crown, \PN. It's awake now — and so are you.
> Heave the fallen brass orrery ring off Commander Marchetti! (marchetti)
  Script: pf_choose(:ch13_fault, :marchetti); Variable V113 ROWAN_STATUS = 6 (drowned)
  (You and your Pokémon wrench the brass ring high enough for bleeding Marchetti to drag clear!)
  (Behind you, the dock sinks completely under black water. Wick's crew dives too late. Juno freezes on the broken stairs: "...Uncle Rowan.")
  [portrait: MARCHETTI, neutral] *(whispering to you alone)* I owe you a life.
  (MARCHETTI_TURNED! She will stand the Directorate down during Ch21's hijack — while Teo/Thistle/Wick lead the Lantern Hollow!)
Switch S137 CH13_FAULT = ON. V134 = 9.
```
*(Overnight ripples of `S137`: Bleed leaps forward across Velmora [early maps shift to Bleed-spread encounter tables!]; AND **the southern sea pulls back miles from Zenith's cliffs, draining the Sump beneath Nadir to expose the towering drowned golden spires of ancient AURELIA!** Optional Map `748` **Shattered Sky** opens overhead holding the first **Zygarde Core**!)*

---

## Dawn on the Athenaeum Steps — **"Father's Secret Articles"** (**END OF ACT III**, `V134 == 9 → 10`)
```
(Dawn glitters across shattered panes on Lucent's steps. Overhead, the upside-down Speculum carries a vast jagged fissure. Ilsa descends with her earmuffs around her neck holding a heavy white-waxed envelope.)
[portrait: ILSA, neutral] My father's Secret Articles — the clauses the Accord never teaches.
[name: Ilsa] Don't break the wax yet. Find Bastian Ore in Cragholm first. He was THERE in AF 290.
(Received: SECRET ARTICLES [sealed].)
[portrait: ILSA, sad] I'm going back inside to sit with my father. Neither of us will speak.
(She turns back through the doors. Alone on the steps, in every broken pane of glass around your boots, six vast black wings silently fold... unfold... and fold.)
```
> [!NOTE]
> **PARKED FUTURE RUIN ROUTE SEAM (Rule #10):** This exact dawn beat — End of Act III right before the Act V War escalates — is the clean reserved divergence seam for the future Ruin Route (strictly inactive during Main Story!).

```
TITLE CARD: END OF ACT III — FAULT LINES.
V134 = 10. Variable V101 STORY_ACT = 4. V102 STORY_CHAPTER = 14.
CHAPTER CARD: Chapter 14, "Under the Mountain" (ACT IV · THE DROWNED CROWN — Player Cap 76 unlocked!).
QUEST LOG: "Eighteen Roads" — Cross Antumbra's border into Ossaria's Bone Sands and seek Bastian Ore in Cragholm (Gym 13, Cap 76)!
```
