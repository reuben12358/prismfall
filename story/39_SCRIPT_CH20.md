# Script: Chapter 20 — "The Festival of Champions" (Crownhaven · Days 0–7 · Player Cap 95 · Entrants Lv 95 · Grand Final Sovereign Valen Lv 100)

> **SUPERSEDED (2026-12-26).** This is the story before the December reboot: do not build, cite or review from it. The built story is `story/50` to `70_REBOOT_SCRIPT_*.md`; the story that ships is v8 (`CANON.md` section 3). See `CANON.md` at the repository root.

> **Levels and caps** in this script are from when it was written (the 12-07 reboot); the game's are in `design/LEVEL_CURVE.md` and `pbs/trainers.txt`.

> **Final playable script** for Chapter 20 (**Act V — Sovereign**, 2026-12-10 Story Buff-Up).
> **Maps:** **Crownhaven** (`480–519`: Basilica Steps, Basilica Crypts `485`, Meridian Prism Arena [floor, stands, Wardens' box, tunnel], Court of Eight Pavilions, Glassfall Memorial Garden `489`, Garden Court, Basilica Square, Sovereign's Sanctum, Crownhaven Terrace, Concordance Spire scaffold, Festival Grounds, Pilgrim's Rest room, Glassfall Scar `888`).
> **Level Cap & Underdog Law (LOCKED):** **Player Cap is `95`** throughout the entire Festival! **ALL tournament entrants (`R16 Juno J4`, `QF Kaito Ren`, `SF Kestrel K8`) field full 6-Pokémon teams at `Lv 95`!** **The Grand Final Sovereign Valen Corrigan battles at `Lv 100` against your `Cap 95` party** — earning the Champion title as a true underdog legend before Chapter 21 unlocks Cap `100`!
> **Festival Integrity Law:** Original Prismfall cast ONLY inside the Festival bracket (zero sister-game cameos in the tournament; cameos live strictly in optional Glass-rift sidequests).
> **Order:** Follows `story/38_SCRIPT_CH19.md`. Chapter 21 (`40_SCRIPT_CH21.md`, *"The Shattered Crown & The 18-Plate Chord"*) opens immediately on the Coronation Podium!
> **Sources:** `08_ACT_V.md`, `14_WAR_AND_BLESSING.md` Part A, `10_CHOICES_ENDINGS.md` §3, `13_CUTSCENES.md` (`FH-1`–`FH-6`), `15_COMEDY.md` (Ch20 `"The Good Tea"` + Strict No-Jokes Zone from Corvin's warning onward!), `16_SIDEQUESTS_AND_BONDS.md` (`CR_OCTAVE_NINTH_VERSE`, `CR_EIGHTEEN_SHRINES`, `CR_LOST_PROPERTY`, `CR_DELEGATION_DISPUTE`, `CR_MASQUE_INVITES`, `CR_HOLLIS_LEDGER`, `CR_VALENS_ERRAND`, `CR_ACCORD_CHAMPIONS`, `NA_BEDSIDE_MANNER`, `CB_ILSA_VALEN_OWL`, `CB_ROOK_TAMSIN_RIBBON`).

## Conventions
- **Zero Narration Boxes:** All action, staging, camera cuts, and Pokémon cries live strictly in `[bracketed stage directions]`, never printed as prose narration boxes.
- **Festival Manager:** `Prismfall::Festival.next_match` runs R16 (`Lv 95`), QF (`Lv 95`), SF (`Lv 95`), and Grand Final (`Lv 100` vs. Player Cap `95`), healing automatically between rounds. `Prismfall::Festival::Draw.set_day(n)` sets Days `0–7`.
- **Portrait Cast:** All 18 Wardens, Valen (gloveless crystal arm), Voss, Kestrel, Juno, Ilsa (earmuffs off after `:sq_little_owl`), Larch, Calla, Edda, Rowan & Teo (by flag), Morwen (echo), plus 1-portrait side cast: Envoy Okoro (`OKORO`), Chancellor Hollis (`HOLLIS`), Carol & Vesper (`CAROL`, `VESPER`), Queen Maelis (`MAELIS`).
- **Plain `[name: X]`:** Hierophant, Prism Choir, Saltmere Players, Festival Crowd, Grounds Ladder challengers, Sanctuary Physician.
- **Counter `V141` (`CH20_STEP`):** `0` Day 0 Arrival · `1` Draw & `:ch20_colors` · `2` Day 1 Ceremony & Vision (`S156`) · `3` Day 2 R16 Juno (`J4`, Lv 95) · `4` Garden Court · `5` Day 3 Exhibitions, Pavilions & Okoro (`:ch20_envoy`) · `6` Day 4 QF Kaito Ren (`FH-5`, Lv 95) · `7` Day 5 `"The Good Tea"` & Corvin's Warning · `8` Night of Masques (`S157`), Ilsa↔Sigrun & Rook↔Tamsin · `9` Calla (`:ch20_calla`) · `10` Valen's Audience (`:ch20_audience`, `S158`) · `11` `"Little Owl"` (`:sq_little_owl`) · `12` Interlude V (Valen) · `13` Day 6 SF Kestrel (`K8`, `FH-6`, Lv 95 — dynamic `S971` branch!) · `14` Morwen's Letter & Basilica Roof · `15` Eve of Day 7 — "The Last Ordinary Night" & Edda · `16` Day 7 Dawn Tunnel & **GRAND FINAL: Sovereign Valen (`Lv 100` vs. Cap `95`!)** (`V102 = 21`).
- **State Set Here:** `S155 CH20_VEIL_GATE_OPEN` stays **OFF**; `S156 CH20_CEREMONY_DONE`, `S157 CH20_MASQUES_DONE`, `S158 CH20_AUDIENCE_DONE`, `S971` (optional Day-0 Basilica Crypts Gauntlet), `V114 KESTREL_STAGE = 5`, `V119 INTERLUDE_ACTIVE = 5 → 0`. Keys: `:ch20_colors`, `:ch20_envoy`, `:ch20_calla`, `:ch20_audience`, `:sq_little_owl`. Game Over: `GO_EARLY_CROWN`. Key Item: `MORWEN'S LETTER`.
- **Strict No-Jokes Zone:** Ceremony Vision (`V141 1 → 2`), and **permanently from Corvin's Day 5 warning (`V141 7`) through the Grand Final and all of Chapter 21!** `"The Good Tea"` (Day 5 morning) is the final laugh before the climax. *(Eve of Day 7 is warm, quiet, tender human conversation — zero comic gags.)*

---

# CHAPTER 20 — "The Festival of Champions"

**Chapter start:** `V102 = 20`, `V141 = 0`.
`Script: Prismfall::Festival.start` · `Script: Prismfall::Festival::Draw.set_day(0)`

---

## Day 0 — Arrival, Consent Banners & The Draw (`V141 == 0 → 1`)
```
[Crownhaven above the clouds: pale limestone domes, bronze bells chiming the hour, and eighteen soaring silk banners rippling down the grand promenade. At the caldera's center blazes the brand-new Meridian Prism Arena — eighteen sides of hammered gold and glass.]
[Under the first silk archway stands Tamsin Loom with three brass pins clenched gently between her teeth and a measuring tape draped round her neck. Her Galvantula hangs happily from a banner pole, smoothing a loose stitch.]
[portrait: TAMSIN, happy] \PN! You actually made it! Look up — quick, before the wind twists Dread!
[name: Tamsin] All eighteen! I finished hemming Nyx's banner at three in the morning — sorry, my hands are all pricked up, don't look at my thumbs!
[portrait: TAMSIN, neutral] Listen, though — keep an eye on the trim tomorrow morning once the bells ring.
[name: Tamsin] Granny taught me an old Briarwick dye-trick. I wove plain truth-thread into every hem — white for every Warden ready to open their hand, grey for the ones still gripping tight.
[portrait: TAMSIN, happy] You'll see the whole continent's heart hanging right over our heads. Welcome to Crownhaven!
```
- **Tamsin's Eighteen Consent Banners (Day 1+):** Each Warden's banner hangs **white** (consents to Return) or **grey** (refuses), letting you inspect the continent's exact readiness before Arceus!
- **The Veil Gate Stays Shut (`S155 = OFF`):** On the Basilica steps, Chancellor Hollis pleads (*"Just one ceremonial night, Archseer!"*); Archseer Dask refuses (*"The Glass is leaking already. I won't open a door inside a cracking wall."*).
- **City Sidequests Open (`16_SIDEQUESTS_AND_BONDS.md`):**
  - **`CR_EIGHTEEN_SHRINES`:** Visit Crownhaven's eighteen Plate shrines to hear the original AF 0 Concordance vows.
  - **`CR_LOST_PROPERTY`:** Court of Eight Pavilions lost-property tent — every single day its sole logged item is **Kestrel's smoked-eel receipt from Ebbmouth**!
  - **`CR_DELEGATION_DISPUTE`:** Quiet a heated pavilion clash between Isenmar, Ashkaar, and Ossaria stewards.
  - **`CR_HOLLIS_LEDGER`:** Uncover Hollis's secret Accord-Meridian financing ledger in the Basilica clerk's office.
  - **`CR_VALENS_ERRAND`:** Deliver a quiet unsigned bouquet of sea-thrift to the Glassfall Memorial for Sovereign Valen.

### Basilica Steps at Dusk — **The Draw (`CHOICE :ch20_colors`, `V141 == 0 → 1`)**
```
[Sixteen tournament entrants form a wide crescent before Hierophant Maud Ellery's crystal lottery bowl. At the far end of the arc, Kestrel keeps his eyes fixed on the paving stones; Juno waves discreetly beside her lapel. Your name is read third: "The Unimprinted. Of —" — the Hierophant pauses, waiting for a kingdom's banner.]
[portrait: MAELIS, neutral] Wear Elowen's green, child. The forest remembers who spoke for it when crowns forgot.
[name: Zenith Councillor] Zenith offers its crisp white coat — Meridian Concord always backs bright, forward-thinking talent.
[portrait: NYX, smug] Nadir's black, sweetheart. Independent as of Tuesday. Watch Chancellor Hollis turn purple if you put it on.
[portrait: LARCH, neutral] Or none of them at all. Turn to page nine of the original Accord Charter, Chancellor — yes, the dusty page nobody reads.
[name: Larch] "The Unsworn." Nobody has walked onto Crownhaven's floor under plain cloth in sixty years. Still completely legal.
> Wear Elowen's colors. (elowen)     # ACCORD -1
> Wear Zenith's colors. (zenith)     # MERIDIAN +1
> Wear Nadir's colors. (nadir)       # HOLLOW +1
> Enter as "The Unsworn." (unsworn)  # RES +1 (echoes "one of no color"!)
Script: pf_choose(:ch20_colors, <choice>)
Script: Prismfall::Festival::Draw.resolve_delegations
V141 = 1.
```

---

## Day 1 — Opening Ceremony: **The 18-Plate Procession** (`V141 == 1 → 2`, `S156` — Key Event 1)
`Script: Prismfall::Festival::Draw.set_day(1)`
```
[Dusk. Forty thousand people pack the eighteen tiers of the Meridian Prism Arena. Eighteen Prism Choir cantors rise in the white loft, singing the ancient counting rhyme as all eighteen Wardens descend the Sovereign's Stair in exact Reboot Gym Order!]
```
1. **Kaito Ren** *(Fist)* · 2. **Dorian Pell** *(Blank — sweeping four-side bow)* · 3. **Tamsin Loom** *(Insect — sewing pins still on her cuff)* · 4. **Marisol Reyes** *(Splash)* · 5. **Rook Calder** *(Zap — cracked cradle; Meridian guard carries it if `:ch16_rook == :leak_now`)* · 6. **Sahar Ostrand** *(Earth)* · 7. **Corvin Mott** *(Toxic — carrying `pf_wenlow_tin` inside his coat; Choir porter if not `CORVIN_FREED`)* · 8. **Brann Holloway** *(Flame)* · 9. **Juno Hale** *(Meadow)* · 10. **Anja Sorrel** *(Icicle)* · 11. **Odessa Gale** *(Sky)* · 12. **Ilsa Marr** *(Mind)* · 13. **Bastian Ore** *(Stone — leaning on Pip)* · 14. **Ysolde Ashgrave** *(Spooky)* · 15. **Magnus Strade** *(Iron — under guard if `MAGNUS_EXPOSED`)* · 16. **Nyx Calloway** *(Dread)* · 17. **Celestine Aubade** *(Pixie)* · 18. **Sigrun Ashfall** *(Draco)*.

```
[At the Concordance Ring's glowing heart stands Sovereign Valen Corrigan in ceremonial white, cracked Crown resting on his silver hair. Slowly, without a word of pageantry, he unbuttons and draws off his left grey glove.]
[Blinding prismatic crystal gleams from his knuckles clear to his collarbone in all eighteen colors. Forty thousand throats make one stunned, hollow sound.]
[The Concordance Ring ignites! Crownhaven's twilight sky ripples overhead like struck lake-water!]
[anim: PC chest-shard flares bright white; full-screen fade to white; 60f hold]
[Inside pure white silence hangs an immense eighteen-spoked wheel — every single socket empty. One luminous golden eye opens.]
[name: ???] ...Little light.
[name: ???] You have carried me far across the broken roads.
[anim: snap back to stands floor; Juno kneeling beside you steadying your shoulders, your Starter whining anxiously against your cheek]
[portrait: JUNO, panic] \PN! Hey — hey, breathe! Look at me, you're okay, you're back in the stands!
[Below on the Ring, Sovereign Valen ignores forty thousand gasping voices and stares straight up at your seat. Beside the Mind Plate pylon, Provost Ilsa Marr pulls her earmuffs down half an inch — and flinches violently at the sheer, quiet agony roaring inside her father's mind.]
Switch S156 CH20_CEREMONY_DONE = ON. V141 = 2.
```
- **Rook's Jumbotron Leak (if `:ch16_rook == :hold`):** Every arena screen hijacks instantly to Spire's vault tape showing **Sabine Kroll** swiping a Meridian keycard! Voss never blinks (*"Rogue contractor. Internal inquiry ongoing."*), while Envoy Okoro underlines one fierce line in her notebook!
- **Gift EventMon:** Arena usher gifts **Indeedee "Usher"** (`Lv 65`, Psychic Surge).

---

## Day 2 — Round of 16 (`Lv 95`, Cap `95`): **Juno Hale `J4`** (`V141 == 2 → 4`)
`Script: Prismfall::Festival::Draw.set_day(2)` · `Script: Prismfall::Festival.next_match` *(Player Cap `95` · Full 6-Mon Opponent `Lv 95`!)*
- **Canonical Default — `Juno Hale` (`J4`, Lv 95):**
  ```
  [The Prism Arena floor blooms into `:FLOWER_GARDEN`! Standing across the chalk line in her Verdance Warden's cloak — Aunt Elin's Ever-Bloom wreath still tilted slightly over her curls — bounces Juno Hale. Beside her boots stands Tsareena "Sweetpea", adjusting her crown-calyx with regal dignity.]
  [portrait: JUNO, happy] Okay — okay, don't laugh if my voice cracks, I practiced this speech in the mirror six times and forgot literally all of it the second I walked out the tunnel!
  [name: Juno] Look at us, \PN! Remember Ferrow's foggy dock?! Sweetpea was this tiny little Bounsweet hiding behind my satchel, and I spilled half my seed packets trying to challenge you to a one-on-one!
  [portrait: JUNO, neutral] Eighteen roads later, I'm standing here wearing Uncle Rowan's cloak — and I'm not scared of what's in front of us anymore.
  [if OGERPON_TRUSTED]
    [Ogerpon hops cleanly onto the petals beside Juno, tilting its green mask cheerfully toward your foreign Starter!]
    [portrait: JUNO, happy] Look — even Ogerpon wanted a fair rematch with your partner!
  [portrait: JUNO, happy] No holding back, best friend! Let's show Crownhaven what grew out of Hale's Bramble!
  # LOCKED Full 6-Mon Team (Lv 95 — ZERO phantom Starter-Evo!):
  #   Florges "Everbloom" (93) [or Ogerpon (94) if OGERPON_TRUSTED; Roserade (93) otherwise]
  #   Whimsicott (94) · Lilligant (94) · Shiinotic (94)
  #   Mega Gardevoir "Veil" (95 — caught in Ch13, Rowan's Keystone Ring answering her!)
  #   Ace: Tsareena "Sweetpea" (95 — Juno's Prologue Lv 5 Bounsweet grown up!)
  ```
  - **Mega Evolution Bark (`Mega Gardevoir "Veil"`):** `[bubble: JUNO, happy, sparkle] "...Oh! There you are, Veil! Ready when you are!"`
  - **Post-Match:** `[Juno drops into a joyful, breathless grin, throwing both arms around Tsareena's waist before rushing across the petals to clasp your hands.]`
    `[portrait: JUNO, happy] Best fight of my whole life! Go win this whole ridiculous mountain, \PN — I'll be yelling loudest from the rail!`
- **Dynamic Choice Swaps (`10_CHOICES_ENDINGS.md` §3):** **Marisol** *(Right of Grievance if Teo died & Bond ≤ 2: "Let's see you run past ME.")* · **Anja** *(if `ANJA_EXPOSED`: "Ice remembers.")* · **Rowan "the Gardener"** *(if spared with Mercy + High Hollow; Juno yields her seat: "One last garden, child. Then no more masks.")*.
- **Other R16 Highlights (`FH-1`, `FH-3`, `FH-4`):** Kestrel advances cleanly; Valen advances; Kaito advances; Sigrun advances.

### Garden Court Beat (`V141 == 3 → 4`)
```
[if ROWAN_ALIVE]
  [Behind the arena hedges, Juno and Rowan Ashby sit exactly one person's width apart on a sunlit limestone bench, neither speaking until footsteps crunch over gravel.]
  [if TEO_SAVED]
    [Teo Reyes walks over flexing his glass-tinted left fingers, smiling softly.]
    [portrait: TEO, neutral] Hey, old man. Doctor Mott finally cleared me to walk the stairs.
    [name: Teo] Thought somebody ought to tell you — I heard everything while I was Fixed.
    [name: Teo] Every night you sat by my cot talking about Aunt Elin's plum trees? Heard every word. They aren't gone, Rowan. They're just waiting for the rain to stop.
    [Rowan's breath hitches; he slips to one knee on the grass weeping quietly into his soil-stained hands. Juno slides straight across the bench and folds her fingers tight around his wrist for the very first time since Ironreach.]
  [else]
    [portrait: JUNO, sad] Corvin says the Fixed are still dreaming behind the glass, Uncle Rowan.
    [name: Juno] I can't un-do Ironreach. I can't un-burn Lumen. Still — I'm choosing to believe Aunt Elin hears us.
    [She reaches over and takes Rowan's weathered hand slowly, as if either of them might break.]
[else]
  [Juno sits alone on the stone bench holding one pressed Bride Tree lily between her palms, quietly sliding aside to leave you warm room beside her.]
V141 = 4.
```

---

## Day 3 — Exhibitions, Pavilions, Wenlow's Empty Seat & Envoy Okoro (`V141 == 4 → 5`)
`Script: Prismfall::Festival::Draw.set_day(3)`
- **`CR_OCTAVE_NINTH_VERSE` — The Eevee Octave (`489` Memorial Garden):** After helping Carol and all seven road singers, **Vesper Lindqvist** challenges you to the 8-Eeveelution Z-Move Gauntlet + Eevee **"Amen"** (`Extreme Evoboost`), awarding an **Eevee** and **Eevium Z** (woken by your Cragholm Warden's Ring!).
- **Exhibitions & Festival Grounds:**
  - **Pageant Bout** (Dorian & Rook duet for the cameras), **Ebb Guild Exhibition** (Marisol while Teo heckles happily if `TEO_SAVED`), **Juno's Garden Match** (if swapped out of R16).
  - **`CR_ACCORD_CHAMPIONS` (Grounds Ladder — 12 Challengers, `Lv 91–94`):** One original champion hopeful per kingdom pavilion (Weaver Maud, **Glacier-Scout Sten** `[HARPOONER,Sten]`, Streamer Kiri, Foreman Dunmore, Moon Broker Silas, Wyrm Rider Tova, Lamp-Runner Tansy, Well-Keeper Nasim, Lantern Acolyte Osric, Embalmer Thessaly, Wardguard Aldous, Cantor Anselm).
  - **Gift EventMon:** Sweets stall gifts **Alcremie "Festival"** (`Lv 65`, Sweet Veil).
  - **Sliver Exchange Tier 100** at Larch's stall (final 6 Glassfall Slivers hidden in Arena Stands, Memorial Garden, Basilica Bell, Spire Scaffold, Sanctum Window, and Glassfall Scar's child-sized space!).
  - **`CR_MASQUE_INVITES`:** Help Dorian quietly slip secret banned-play invitations to trusted Wardens & guests without alerting Hollis's clerks!

### **`NA_BEDSIDE_MANNER` — Corvin's Pavilion & Wenlow's Empty Seat (`pf_wenlow_tin` Tribute!)**
```
[Outside Nadir's black-cloth pavilion, Dr. Corvin Mott splints a bruised Hawlucha's wing beside a tidy camp table, Toxapex dozing by his heel. Placed carefully beside Corvin's chair sits one extra empty wooden stool — with Wenlow's dented bandage tin (pf_wenlow_tin) and an untouched mug of warm MooMoo Milk resting neatly upon it, guarded by Wenlow's Chansey.]
[if CORVIN_FREED]
  [portrait: CORVIN, neutral] Keep moving, \PN — don't stand there leaking sympathy over my sterile gauze.
  [portrait: CORVIN, sad] The boy never shut up about seeing Crownhaven's eighteen lanterns. Swore he'd climb the highest terrace and drink hot milk till his teeth ached.
  [name: Corvin] So I reserved him the best seat on the terrace. Nobody has the poor taste to sit in it.
  [You lay a crisp Festival ribbon gently beside the dented tin. Corvin's gloved fingers rest on the tin's scratched lid for one still heartbeat — right where Rook's Ch8 Mirefen Polaroid lies safely tucked beneath the gauze — before he straightens.]
  [portrait: CORVIN, neutral] Right. Enough sentiment — hand me that linen roll before this Hawlucha pecks my other elbow and I bill you ₽0.
```

### Concert Tent — **Envoy Delphine Okoro (`CHOICE :ch20_envoy`, `V141 == 4 → 5`)**
```
[Inside a stark white pavilion flies the foreign banner of the Concert of Regions. Envoy Delphine Okoro caps her fountain pen beside a heavy red wax seal marked SEVERANCE.]
[portrait: OKORO, neutral] Good afternoon, Champion-hopeful. The Concert sent me across Hallow Strait to decide permanent Severance — closing Velmora's sea-lanes for a century.
[name: Okoro] Every topside report calls your Bleed an incurable contagion. Bring me hard proof otherwise before sunset, or I stamp the wax.
# Proof requires 2 of 3: LARCH PAPERS · ARBITER BLUEPRINTS · Dreaming-Fixed proof (TEO_SAVED or CORVIN_FREED)!
[if 2 of 3 proofs]
  > Present the evidence. (proof)
    Script: pf_choose(:ch20_envoy, :proof)   # ENVOY_PERSUADED = true!
    [Okoro turns every page slowly, eyes narrowing at Larch's resonance curves and Magnus's Arbiter Engine schematic.]
    [portrait: OKORO, neutral] [emote: dots] ...Induced. Mechanically accelerated. Not caught — caused. And therefore curable.
    [portrait: OKORO, happy] I will file against Severance tonight. The Concert reads what is written on official letterhead — and I write very loudly.
[always]
  > Plead with her. (plea)
    Script: pf_choose(:ch20_envoy, :plea)
    [portrait: OKORO, sad] I believe every earnest word you just spoke, child. I still have to draft Severance on the data in front of me.
V141 = 5.
```

---

## Day 4 — Quarterfinal (`Lv 95`, Cap `95`): **KAITO REN'S 180-HOUR FULL-CIRCLE REMATCH (`FH-5`, `V141 == 5 → 6`)**
`Script: Prismfall::Festival::Draw.set_day(4)` · `Script: Prismfall::Festival.next_match`
*(Cutscene **`FH-5`** from `story/13_CUTSCENES.md` §12 — deliberately mirrors Chapter 1's **`KAI-1`** shot-for-shot, then breaks the pattern!)*
```
[Prism Arena shifts cleanly into sunlit `:COLOSSEUM` chalk and stone! Striding out to the center ring comes your Gym 1 Cap-20 mentor — Kaito Ren, knuckles taped fresh in plain white cloth. Behind him stand ALL his veteran heavyweights from Chapter 1: Machamp, Conkeldurr, Hawlucha, Mienshao, veteran Sawk — and standing calm and proud at Kaito's right hand, grown from the little Aura-flinching Riolu of Elowen Coast, stands LUCARIO! Beside the ringside bench, Kaito's faithful Breloom crosses its arms and grins!]
[Kaito's eyes drop to your hip: all eighteen Warden seals chiming softly together. His bare hand touches the five Poké Balls on his belt — pauses for one unmistakable heartbeat echoing Ferrow's Proving Ring — and drops empty at his side. ZERO Veteran-Swap recalls!]
[portrait: KAITO, happy] Zero seals to eighteen, kid. Look how far your boots carried you.
[name: Kaito] No rookies today. No holding the door half-shut.
[Veteran Sawk snaps its black belt tight with a thunderous Sturdy flash! Beside it, Lucario meets your gaze with blazing, fearless cyan Aura — zero flinching left in its chest.]
[portrait: KAITO, neutral] After Marrowgate — after you stood beside me in Lucent instead of letting me hide behind my jaw-scar — you're the only trainer in Velmora I owe an honest fight.
[portrait: KAITO, angry] Everything I've got! Stand up one more time, kid!
# Full 6-Mon Veteran Squad (Lv 95, Cap 95 — LOCKED):
#   Machamp (93) · Conkeldurr (94) · Hawlucha (94) · Mienshao (94)
#   Sawk (95, Sturdy — the exact Ch1 veteran!) · Ace: Mega Lucario (95 — Ch1's Riolu grown up!)
```
- **Mega Evolution Bark (`Mega Lucario`):** `[bubble: KAITO, happy, sparkle] "Look at him now, kid! Not afraid of a single locked gate!"`
- **Post-Match:**
  ```
  [Mega Lucario drops to one knee, salutes your Starter cleanly with one paw, and grins as Kaito strides across the chalk to clap both hands onto your shoulders, laughing breathlessly.]
  [portrait: KAITO, happy] Ha! Knocked my whole veteran line flat — and Sawk's still trying to figure out how you cracked his belt!
  [portrait: KAITO, neutral] A fist is a promise, \PN. And an open hand is the harder half. Go finish what we started on Elowen Coast.
  ```
- *(Conditional QF Swaps per `10_CHOICES_ENDINGS.md` §3: **Sigrun** [if Ashkaar broken or deep Ruin], **Ysolde** [if `KESTREL_FALLEN`], **Odessa** [5+ close Bonds Harmony draw], or **Celestine** — with Kaito still spotlighted in the opposite QF highlight!)*
- `V141 = 6.`

---

## Day 5 — `"The Good Tea"`, Night of Masques, Ilsa↔Sigrun, Rook↔Tamsin, Valen's Audience & Interlude V (`V141 == 6 → 12`)
`Script: Prismfall::Festival::Draw.set_day(5)`

### Morning — **Comedy Scene Ch20: `"The Good Tea"`** (`15_COMEDY.md` §4 — FINAL JOKE UNTIL EPILOGUE!)
```
[portrait: LARCH, neutral] Sovereign. I brought — it's foolish — kelp tea.
[portrait: BRANN, panic] [emote: sweat] Don't.
[Valen drains the entire steaming cup without blinking.]
[portrait: VALEN, happy] That's rather good.
[bubble: LARCH, shocked, shock] ...THIRTY YEARS! THIRTY YEARS I'VE MADE THAT TEA!
[portrait: BRANN, crying] He's dying, Imelda, his taste buds turned to crystal—
[portrait: VALEN, deadpan] My tongue is fine, Brann. Tastes like the sea I was born by.
[portrait: LARCH, crying] I'm not crying, it's the—
[portrait: VALEN, happy] The tea. Yes. Very strong.
```

### Sanctum Colonnade — **Corvin's Warning (`V141 == 6 → 7`)**
*(STRICT NO-JOKES ZONE begins here through the end of Chapter 21!)*
```
[if CORVIN_FREED]
  [portrait: CORVIN, neutral] A word in the shade, \PN. I've been checking Valen's pulse privately for three days. Don't breathe a syllable to Hollis's clerks.
[else]
  [name: Sanctum Physician] The Accord Council thinks His Grace is merely resting between rounds. He isn't.
[speaker] He has days left — perhaps not even a week. Every breath he takes is holding eighteen roaring Plates quiet with his own crystallizing bones.
[speaker] And he's still going to step onto that Prism Arena floor on Day Seven and give you everything left in his lungs. Be gentle with what you say to him tonight.
V141 = 7.
```

### Basilica Square at Night — **The Night of Masques: *The Gilded King*** (`V141 == 7 → 8`, `S157`)
```
[Lantern-lit timber planks fill Basilica Square beneath a bold crimson banner: THE GILDED KING — BY ANSEL CREWE — FIRST PERFORMANCE IN 248 YEARS.]
[Backstage behind the painted flats, Dorian Pell kneels nervously adjusting a tiny gilded paper crown between Understudy's twitching Eevee ears while Juno steadies a wobbling cardboard pillar.]
[portrait: DORIAN, panic] Hold still, darling! Two hundred and forty-eight years banned and my leading princess is chewing the scenery literally!
[portrait: JUNO, happy] Look, Understudy's totally ready! Wait — Dorian, is Chancellor Hollis actually marching Wardguard down the west arcade?!
[portrait: DORIAN, smug] Marvelous! Nothing boosts ticket buzz quite like an imminent arrest warrant!
[In the back row of the packed square, Rook pulls his hood down beside Tamsin, Rotom tucked dark inside his coat pocket.]
[portrait: ROOK, neutral] Ten thousand viewers would've broken Lumen's servers for this clip, Tam — and honestly? Watching it with my actual eyes beats every lens I ever owned.
[portrait: TAMSIN, happy] Shh — look! Dorian left his silver cane in the wings!
[Dorian Pell steps out to the candlelit apron — without his velvet cape, without his cane, dropping every single matinee flourish for the first time in thirty years.]
[portrait: DORIAN, neutral] Ladies, gentlemen, assorted crowns, visiting delegates, and one visibly perspiring Chancellor in the third row.
[portrait: DORIAN, happy] For thirty years I staged the polite version of our history because polite lies pay the theatre rent. Tonight I drop the mask. Tonight we tell the truth!
[The Saltmere Players burst into motion! Painted banners sweep across the boards enacting the AF 0 Blight, King Aurelius raising the Gilded Chain, Arceus shattering itself into eighteen Plates, and Aurelia sliding beneath the cliffs! In Act II, Understudy trots proudly onstage wearing infant Princess Maren's paper crown — earning a deafening standing ovation at last!]
[From the moonlit wings steps Celestine Aubade barefoot, voicing Princess Maren aloud in a square where everyone knows she cannot speak a single lie.]
[portrait: CELESTINE, sad] "I broke my father's chain and drowned my father's city."
[name: Celestine] "Both are true. I would break the chain again."
[Chancellor Hollis storms to the stage steps flanked by six tense Wardguard officers — only for Kaito Ren to step silently across the bottom stair beside Mega-ready Lucario, backed immediately by Marisol and [if TEO_SAVED] Teo's Ebbmouth dock-strikers!]
[portrait: HOLLIS, angry] Warden Ren! Clear these steps — this play is sedition under the Concordance Articles!
[portrait: KAITO, neutral] It's a three-hundred-year-old play, Chancellor. Sit down on the bench. You might learn something you skipped in clerk-school.
[The Wardguard lower their Poké Balls and step back. Onstage, the actor in crimson velvet lifts a painted wooden chain straight toward the stars!]
[name: Gilded King (actor)] "If heaven will not kneel, then mortals will forge a chain!"
[Every single face in Basilica Square turns slowly up toward Meridian's gilded balcony. Standing completely alone beneath the lanterns, Aurelian Voss smiles warmly and begins to applaud.]
[portrait: VOSS, happy] Bravo, Master Pell! Truly moving — they finally cast the king correctly.
Switch S157 CH20_MASQUES_DONE = ON. V141 = 8.
```

### Backstage & Wardens' Corridor — **Ilsa ↔ Sigrun Truce & Rook ↔ Tamsin Ribbon**
- **`CB_ILSA_VALEN_OWL` (Part 1 — Ilsa & Sigrun's Backstage Truce):**
  ```
  [Behind the painted Sun Court flats, Valen's estranged daughter and Valen's chosen dragon-heir find themselves elbow-to-elbow in the narrow dark alcove as applause fades outside.]
  [portrait: SIGRUN, neutral] You wrote me a two-line letter at Wyrmrest, Provost. Read like a harbor tariff notice.
  [portrait: ILSA, neutral] You flew straight into Hrothgar's war anyway. Didn't seem like poetry would have slowed you down.
  [Sigrun leans one shoulder back against the canvas brace, letting out a quiet, wry breath.]
  [portrait: SIGRUN, sad] In Lucent you told me he taught me how to hold a Dragon and taught you how to shut a door.
  [name: Sigrun] You didn't know the punchline yet: both our fathers loved crowns more than their daughters, didn't they?
  [Ilsa goes completely still for two heartbeats. Her Hatterene lowers its brim quietly beside her skirt. Slowly, deliberately, Ilsa slips her thick earmuffs off her ears and lets them rest round her collar.]
  [portrait: ILSA, sad] ...He's so quiet in there now, Sigrun. Not cold — just tired down to the marrow.
  [name: Ilsa] Walk with me to the Sanctum tonight. Please. I don't want to knock on that door alone.
  [portrait: SIGRUN, neutral] Try and stop me, little owl.
  ```
- **`CB_ROOK_TAMSIN_RIBBON` (Rook & Tamsin's Slow-Burn Payoff):**
  ```
  [A quiet stone arch outside the Wardens' lounge. Zero Rotom drone. Zero audience. Rook wears his plain dark hooded jacket; Tamsin steps close, her ink-stained fingers trembling only slightly, and pins a hand-woven moth-silk ribbon neatly onto his collar.]
  [portrait: TAMSIN, blush] There. Zero sponsor logos, zero neon — just plain Briarwick silk. Sorry if it's crooked, my hands are still shaking from Hollis—
  [portrait: ROOK, happy] Hey — breathe, Tam. It's dead straight. Best merch I've ever worn in my whole life.
  [portrait: ROOK, neutral] And look — Rotom's asleep in my pocket. Not filming it. Not posting it. Just keeping it.
  [portrait: TAMSIN, happy] Come back alive after Day Seven, Rook Calder. We're opening a real studio — looms on the left, your sound-desk on the right.
  [portrait: ROOK, happy] Deal. First track's all yours.
  ```

### Crowd Edge — **Calla Wren (`CHOICE :ch20_calla`, `V141 == 8 → 9`)** *(if `:ch16_rook == :hold` or `MAGNUS_KEPT_FAITH`)*
```
[In the shadows beside the Basilica fountain stands Calla Wren without her Meridian lapel pin, gripping a folded oilskin folder tight against her ribs.]
[portrait: CALLA, sad] I scanned you on Ferrow's dock ten months ago, \PN. Logged your NULL code and handed Aurelian Voss your footsteps for half a year.
[name: Calla] I told myself I was just filing forms. Then Mirefen burned. Let me do one honest thing before Day Seven.
[name: Calla] I pulled partial Arena Engine schematics for Professor Larch — and if I slip back into Spire's basement tonight, I can copy the full breaker grid too.
> Shelter her on Edda's boat. (shelter)      # 1 Engine crack, Calla lives! RES +1
  [portrait: CALLA, sad] ...You'd rather take half a map than watch me get caught? Thank you, \PN. Tell Larch I'm sorry I took so long.
> Send her back for full schematics. (send_back)  # 2 Engine cracks, Kroll catches her on the stairs. RES -2
  [portrait: CALLA, neutral] Understood. Give Larch the first half — I'll get the rest out by midnight.
> Turn her away. (turn_away)                 # MERIDIAN +1
  [portrait: CALLA, sad] ...Fair enough. I earned that.
Script: pf_choose(:ch20_calla, <choice>)
V141 = 9.
```

### Sovereign's Sanctum — **Valen's Private Audience (`CHOICE :ch20_audience`, Authored PC Speech #3, `V141 == 9 → 10`, `S158` — Key Event 2)**
```
[Candlelight and a narrow iron camp bed — zero throne, zero silk canopy. Sovereign Valen sits on the edge of the mattress in plain wool shirtsleeves, his gleaming crystal left arm resting heavily on a folded linen pillow. Beside the hearth sits a half-finished cup of Larch's kelp tea.]
[portrait: VALEN, happy] Come in, \PN. Close the latch before Brann sneaks back in to check whether I've eaten my broth. He's been hovering like an overprotective Coalossal since Tuesday.
[portrait: VALEN, neutral] Sit down. I won't give you a throne-room defense. You walked eighteen roads; you've earned an honest explanation from a tired old man.
[portrait: VALEN, sad] Morwen Vane didn't crack the Crown in AF 290. Aurelian's buried coils did.
[name: Valen] And I let the Accord pin her name to the glass anyway — because if the seven kings heard the Crown itself was cracked, the war you just stopped on Ossaria's dunes would have started ten years early.
[name: Valen] I traded one brave woman's honor to buy a continent ten quiet winters. And the worst confession I owe you? I hate myself for it — and I'd still make the same ugly trade tomorrow.
[portrait: VALEN, neutral] When you defeat me on Day Seven — and after watching you dismantle Kaito's full squad yesterday, I have zero illusions about my knees holding up — I mean to crown you Sovereign.
[name: Valen] Your Legend splinter will mend the fissure in the Crown and hush all eighteen Plates for another century.
[portrait: VALEN, sad] [emote: dots] You will be... impossibly lonely up here, child. Every friend you love will age while you sit still holding the sky. I am deeply sorry. I see no other door.
> "There's another door. The Hymn. We give them back." (return)
  Script: pf_choose(:ch20_audience, :return)   # VALEN +2, RES +1
  \pf[PLAYER,neutral] There's another door, Valen. Celestine's Hymn. We don't lock the Plates down — we give them back.
  [portrait: VALEN, angry] Give them back?! Let eighteen cities go dark in one night?! Watch Lake Rime drown Anja's harbor and autumn kill Verdance's orchards?!
  [if has THE HYMN OF RETURN]
    \pf[PLAYER,neutral] "Not chained, not broken, not bought, not crowned — given back, as a gift is found."
    [Valen freezes dead still, crystal arm catching the candle-flame.]
    [portrait: VALEN, shocked] ...Princess Maren wrote that verse. I read the half-chorus for thirty years and assumed the rest was only an old nursery rhyme.
    [portrait: VALEN, sad] ...Could eighteen frightened kingdoms really open their hands at once?
> "Then I'll wear it. Somebody has to." (keep)
  Script: pf_choose(:ch20_audience, :keep)     # VALEN +3
  \pf[PLAYER,neutral] Then I'll wear the Crown. Somebody has to keep them breathing.
  [Valen bows his white head and weeps once — silently, without raising his good hand to hide his face.]
  [portrait: VALEN, sad] Fifteen years old, and already talking like a Sovereign. Forgive me, child.
> "Nobody decides that for me." (refuse)
  Script: pf_choose(:ch20_audience, :refuse)   # VALEN +1
  \pf[PLAYER,angry] You don't get to hand me a prison sentence just because you're out of time. Nobody decides my life for me.
  [portrait: VALEN, happy] Good. Truly good. Walk onto that floor on Day Seven and force Velmora to hear your answer yourself.
Switch S158 CH20_AUDIENCE_DONE = ON. V141 = 10.
```
- **☠ `GO_EARLY_CROWN` ("Early Crown"):** Valen stands too fast, trembling, offering to set the cracked Crown on your head tonight so he won't have to hurt your Pokémon in the Final. Let him despite Ilsa's warning → `Prismfall.game_over(:GO_EARLY_CROWN)` (*"The Crown was whole for one second. Then it was Meridian's."*). Refuse → Valen lowers it (*"Day Seven, then. Properly."*).

### Outside the Sanctum — **`"Little Owl"` (`:sq_little_owl` / `CB_ILSA_VALEN_OWL` Part 2, `V141 == 10 → 11`)**
```
[if Ilsa's quest / bond >= 4]
  [As you step out of the Sanctum doorway, Provost Ilsa Marr stands waiting in the candlelight without her earmuffs — Sigrun steady at her shoulder.]
  [portrait: ILSA, neutral] You chose a continent over a daughter for twenty years, Father. Fine. I heard why tonight — every word you never dared say aloud.
  [portrait: ILSA, sad] Then save your continent without making one more fifteen-year-old pay your invoice.
  [Valen stares at his daughter's bare ears, his composure dissolving completely.]
  [portrait: VALEN, sad] [emote: dots] ...Little owl. You took them off.
  [portrait: ILSA, sad] It's quiet enough in here to listen now. Move over — your pillow's crooked.
  [Ilsa sits gently beside him on the narrow camp bed and folds both hands around his warm right palm. Sigrun leans calmly against the hearthstone, standing quiet watch. Both of his daughters stay through his final night.]
  Script: pf_choose(:sq_little_owl, :reconciled)   # ILSA_RECONCILED = true!
[else]
  [Across the dark stone corridor, Ilsa keeps her earmuffs pressed tight over her ears, looks once toward the closed oak door, and turns silently away.]
  Script: pf_choose(:sq_little_owl, :refused)
V141 = 11.
```
- *(Optional Midnight Exhibition: **Morwen's Echo** [`ECHO_MORWEN`] if `KESTREL_YSOLDE_RECONCILED` & `:ch15_kestrel == :resolve`: *"Little one. Let me see what I bought... Good value."*)*

### **INTERLUDE V — "The Last Night" (`V119 = 5 → 0`, Playable as Valen, `V141 == 11 → 12`)**
Walk slowly across the candlelit Sanctum as one-armed Valen. Inspect the desk to write three letters (**To Ilsa** — torn up peacefully if `ILSA_RECONCILED` as she sleeps under his coat!; **To Kestrel** — *"Be better at this than I was"*; **To Whoever Wears It Next** — *"It's heavier on the second day"*). Then inspect the glowing green **Zygarde Cell** on the sill:
```
[portrait: VALEN, neutral] Order, not justice. Thirty years ago I chose order so people could wake up tomorrow. Was I wrong?
[The single emerald Zygarde Cell pulses quietly once in the dark as dawn breaks over Crownhaven.]
V119 = 0. V141 = 12.
```

---

## Day 6 — Semifinal (`Lv 95`, Cap `95`): **REDEEMED KESTREL `K8` (`FH-6`) & Morwen's Letter** (`V141 == 12 → 14` — Key Event 3)
`Script: Prismfall::Festival::Draw.set_day(6)` · `Script: Prismfall::Festival.next_match` *(Player Cap `95` · Kestrel Full 6-Mon `Lv 95`!)*
- **Redeemed Kestrel `K8` (Cutscene **`FH-6`**, `13_CUTSCENES.md` §12 — Dynamically Adapts to Day-0 Crypts `S971`!):**
  ```
  [IF S971 == ON]
    [Kestrel Vane strides out of the players' tunnel onto the blazing `:PRISM_ARENA` floor ALREADY BARE-HANDED — zero Meridian Resonance Gauntlet, only faint pale latch-marks fading across his left wrist! Pinned proudly to the lapel of Morwen's black coat sits a hand-stitched green-and-gold patch: TEAM COMPOST — matching the giant arena scoreboard already flashing TEAM COMPOST above forty thousand cheering voices!]
    [portrait: KESTREL, smug] Already left Aurelian Voss's fancy hardware smashed at the bottom of Princess Maren's Crypts before Day One, didn't I?
    [portrait: KESTREL, neutral] Ten months ago on Ferrow's coast I told you I don't do fair fights. Turns out I lied — and you already beat the worst version of me down in the dark.
    [portrait: KESTREL, happy] No borrowed metal today, \PN. Just equals! Just Morwen's blade, our teams, and the rematch we owe Tidewatch Station!
    [Voice-Polished — weak-spot fix #2: Before the first move, Kestrel draws the unblemished Bride Tree blossom from inside his coat and tosses it clean underhand across the arena rail into the Wardens' box. JUNO catches it against her chest. Neither of them says a word — neither needs to.]
    [AEGISLASH ("Morwen") glides smoothly down from his shoulder, chiming in pure, radiant gold as its royal hilt settles cleanly and willingly straight into Kestrel's bare palm!]
    [if :ch18_kestrel_ring == :give_now]
      [Kestrel lifts his right hand; Morwen's colorless Keystone Ring erupts in blazing prismatic Mega light around Scizor!]
      [portrait: KESTREL, sad] Mum. You answered me down in the Crypts — answer me one more time up under the lights!
      [portrait: KESTREL, happy] Look at that shine, \PN — let's tear this stadium roof off!
  [IF S971 == OFF]
    [Kestrel opens with Voss's glowing Meridian Resonance Gauntlet snapping artificial gold sparks across the arena tiles. Beside him, his evolved AEGISLASH ("Morwen") shudders back two full paces — steel rings clanging in sharp protest — refusing his gloved grip in front of forty thousand spectators!]
    [Kestrel stares down at the humming brass latches biting his wrist, then up into his mother's blade's unblinking eye. His jaw locks clean.]
    [With his bare right hand, Kestrel RIPS the Meridian latches open, wrenches the Resonance Gauntlet clean off his left forearm, and hurls it spinning off the arena floor straight into the outer water moat!]
    [portrait: KESTREL, angry] Ten months ago I told you I don't do fair fights!
    [name: Kestrel] Turns out I lied! If I beat you, \PN — I beat YOU!
    [Voice-Polished — weak-spot fix #2: Before the first move, Kestrel draws the unblemished Bride Tree blossom from inside his coat and tosses it clean underhand across the arena rail into the Wardens' box. JUNO catches it against her chest. Neither of them says a word — neither needs to.]
    [Instantly, Aegislash chimes in pure radiant gold — gliding smoothly forward to settle its hilt cleanly into Kestrel's bare, trembling palm for the very first time!]
    [High overhead, the arena scoreboard flickers — wiping MERIDIAN CONCORD clean beside Kestrel's portrait and replacing it with TEAM COMPOST, submitted quietly by Kestrel himself before dawn!]
    [if :ch18_kestrel_ring == :give_now]
      [Kestrel raises his right hand; Morwen's Keystone Ring finally sings awake, bathing Scizor in blinding prismatic Mega light!]
      [portrait: KESTREL, sad] Mum. Just this once. Answer me.
      [portrait: KESTREL, neutral] ...She'd have hated that Gauntlet. Come on, \PN — show me everything!
  # Full 6-Mon Team (Lv 95): Staraptor (93), Mismagius (94), Houndoom/Gyarados (94),
  #   Starter-Evo (94), Mega Scizor (95, if given ring!), Ace: Aegislash "Morwen" (95)!
  ```
- **Fallen Kestrel Variant (`KESTREL_FALLEN`):** Keeps the Gauntlet locked on until it overloads and scorches his wrist; Meridian medics haul him off into the Engine beneath the floor for Ch21.
- **Hidden Pre-Festival Dual-Timeline Encounter (`Map 485` Basilica Crypts `[18, 42]`, secluded **Sunken Reflection Vault — Morwen's Vigil** accessed via the hidden water-flanked stone causeway behind Princess Maren's Tomb — BEFORE Festival Day 1 Starts; Kestrel vanishes once the opening bells ring!):** If the player beat K1 (`6v6`), remained undefeated across K1–K7, reached `Bond >= 6` with Kestrel, and discovers Kestrel hidden down in the **Sunken Reflection Vault (`Map 485`, `[18, 42]`)** **before Day 1 Opening Ceremony (`!S156 && V141 < 2`)**, Kestrel — having read the unredacted AF 290 Morwen Vane inquest record in the Crypts and refusing to stand on Voss's opening-day dais in Meridian's colors — settles the score in the candlelit reflection sanctuary (`117_Boss_KestrelK5Memory.rb`, **ALL Lv 100** against your Cap 90–95 squad, **FORCED SET MODE**, on the reworked 5-round crucible field **`:ECLIPSE_FINALIS` / "Eclipse Finalis"**):
  - **Phase 1 (`1A → 1B → 1C → 1D → 1E`, ALL Lv 100 Present vs. Past K1 Snapshot — Original Theme: `Battle - Kestrel Unbound.ogg`, one theme for both fights):** Stage 1A opens with a **full 6-Poké Ball opponent preview**, Kestrel's **real opening Poké Ball throw** + 9-Beat intro (*"Kestrel wants to settle the score once and for all!"* → Kestrel sends out Absol & Scizor → player sends out leads → **`:ECLIPSE_FINALIS`** Field Effect → Entry Abilities → Kestrel opening dialogue → **Resonance Guard** battle-start aura VFX `+1 Def / +1 SpD` + `ward_from_flare!`). The instant Present's first 2 Pokémon fall, **zero Kestrel chatter** interrupts — a **textless live-frame glass-shear conversion** (pure visual/audio implication — zero explanatory timeline banner, zero fade to black!) shifts directly into **Past Kestrel**'s deterministic 3-mon `:MEADOW` K1 flashback (**Pokémon 1, 3, 5** in Stage 1B; **Pokémon 2, 4, 6** in Stage 1D — zero Past Kestrel post-stage chatter). After each Past wave falls, the battle converts live back to Present where Kestrel **throws his Poké Balls** for Wave 2 (`Salamence & Alakazam`, Stage 1C — zero post-wave chatter into Past 1D) and Wave 3 (`Mawile & Gallade`, Stage 1E — zero empty post-battle text box!).
  - **First-Fight End → Overworld Dialogue → 3-Act Live-Map Sakuga Intermission → Retriggered B2W2 Battle VS Cut-In (`UNBOUND BLADE` / `Kestrel`):** When Stage 1E finishes cleanly back onto Map 485's candlelit Sunken Reflection Vault (ZERO empty battle message box!), **Overworld Dialogue** fires (3 grounded spoken lines with Desolation portraits) → **Advanced Animation #1** (live-map Sakuga animation right on Map `485` via `025_SakugaCombatEngine.rb` & `act_k5_kestrel_unbound.png`: Resonance Gauntlet overload, six orbiting elemental Z-orbs, real additive `pf_vfx_*` pixel lightning & shockwaves; falls back cleanly to still plates only if `025` is absent) → **Full-Screen Pic Text Shatter CG** (character-harmonized `pf_kestrel_gauntlet_shatter.png`, dialogue directly over full art, ZERO portrait, ZERO black cut, ZERO narration, real additive pixel-VFX 6-orb convergence) → **Advanced Animation #2** (live-map Sakuga animation right on Map `485`: Kestrel wrenches the shattered Gauntlet free and ignites his Unbound stance beneath the Total Solar Eclipse with live map-level impact frames & afterimages!) → **REAL Retriggered Full-Screen B2W2 `PrismfallVS` Battle Cut-In** (`:RIVAL_KESTREL_OVERDRIVE`, title **`Unbound Blade`**, `KESTREL_OVERDRIVE.png`, firing the same theme, **`Battle - Kestrel Unbound.ogg`**!).
  - **Phase 2 (`6v6 SINGLES · Unbound Blade Overdrive`, ALL Lv 100, `:ECLIPSE_FINALIS`, Set Mode):** Unbound Blade Kestrel throws his Poké Balls; all 6 Pokémon (`Absol, Scizor, Salamence, Alakazam, Mawile, Ace Gallade` — all Lv 100!) emerge in base form holding 6 distinct Z-Crystals, then immediately execute a live **Mega Evolution (`:MEGAEVOLUTION2`) + tailored Stat Boost** special action on entry (`ward_from_flare!`; Ace Mega Gallade carries a Rift Shield).
  - **Phase 3 — Seamless Battle Continuation (`"Morwen Returns"` — NO literal clockwork time rewind!) → 3-Shield Aegislash Live Mid-Battle Mega Evolution (`:ECLIPSE_FINALIS`, ZERO heal / ZERO overworld return!):** The instant Phase 2 Mega Gallade falls, the live full-color battlefield **refuses to end** (`"Kestrel: ...No. My knees aren't hitting the stone yet."`) → **Standard Aegislash ("Morwen", Lv 100, Stance Change, Spooky Plate, 3 Shield Pips / `bars: 3`)** swoops back to Kestrel's side on its own in a glowing golden trail (`kestrel_aegislash_return_anim`) and immediately continues the battle against the player's exact surviving party (zero entry stat-buff spam!). **Shield Break #1** triggers LIVE Mega Evolution (`:MEGAEVOLUTION2`) into **Custom Eclipse Sovereign Aegislash** (`PF_AEGISLASH_ECLIPSE_SHIELD` / `PF_AEGISLASH_ECLIPSE_BLADE`) with one crisp unified stat surge (`+1 Atk/Def/SpD/Spe`, `ward_from_flare!`); **Shield Break #2** triggers one crisp 1-beat Sovereign Desperation Surge (`+1 Atk/+1 Spe`, `ward_from_flare!`) for **Final Bar 3**! Breaking Morwen's final bar plays a rising-ember aura-dissipation closing sequence before returning cleanly to Map 485's Sunken Reflection Vault under our hopeful/somber post-battle ballad **`Mood - Kestrel Dawn.ogg`** for an intimate 1-on-1 reflection (ZERO phantom Juno!), awarding the game's **sole `:LIFEORB` (1/1 copy)** (`S971`) **before the Festival begins**, unlocking the **Secret Dawn Spar epilogue** in Post-Game, and **dynamically adapting Day-6 `K8`** (above — without trapping `END_GOLDEN_DAWN` behind Hour-1 `K1` losses!). Once Festival Day 1 starts (`S156`), Kestrel is gone from `[18, 42]`, leaving only six scorch-rings and a torn strip of Meridian black cloth beside the water.
- **Morwen's Sealed Letter (`V141 == 13 → 14`):**
  ```
  [After K8 concludes, forty thousand spectators fall completely silent as Warden Ysolde Ashgrave walks calmly onto the arena tiles in black lace and places a wax-sealed envelope into Redeemed Kestrel's bare hands.]
  [portrait: YSOLDE, neutral] Ten years I kept her seal unbroken, Kestrel. You're ready to read it now.
  [Sitting beside you on the quiet players' tunnel bench, Aegislash floating low at his shoulder, Kestrel breaks the dark wax and reads Morwen Vane's handwriting aloud:]
  [portrait: KESTREL, sad] "Kestrel. I didn't fail. I chose. There was a child in the light and I was nearest, and I'd have wanted someone to choose you."
  [name: Kestrel] "Be the kind of Vane that's nearest when it matters. I love you more than my seat, more than my name, more than my Plate. — Mum."
  [A single tear drops straight onto the ink. Kestrel wipes his sleeve across his jaw and meets your eyes with quiet, unbreakable steadiness.]
  [portrait: KESTREL, neutral] ...Then you take Valen tomorrow, \PN. Take him for both of us.
  [if :ch18_kestrel_ring != :give_now]
    [You press Morwen's Keystone Ring into his open palm here; it chimes softly on his bare finger at last.]
  ```
- **Other SF Highlight (`FH-2`) & Basilica Roof:** Valen defeats Sigrun (*"He beat me with an arm made of glass... He did it so I wouldn't have to wear it, didn't he."*). `V141 = 14.`

---

## Eve of Day 7 — **"The Last Ordinary Night"** (Crownhaven Terrace & Pilgrim's Rest, `V141 == 14 → 15`)
*(Playable warm lantern-lit terrace hangout overlooking the moonlit cloud-sea — Scarlet/Violet Area Zero warmth with every surviving companion and their partner Pokémon out of their Poké Balls talking about ordinary life AFTER the Plates!)*
```
[Crownhaven's western stone terrace after midnight. Warm paper lanterns sway gently above the moonlit sea of clouds. Away from forty thousand spectators, your surviving friends sit scattered across benches and stone railings with their partner Pokémon lounging freely around a single brazier of toasted chestnuts and hot cider.]
[Your foreign Starter trots from friend to friend, nudging knees before curling warmly right beside your boots.]

[Talk to Juno — sitting cross-legged with Tsareena "Sweetpea" brushing petals off her coat, Gardevoir "Veil" humming softly, and (if OGERPON_TRUSTED) Ogerpon peeking curiously around a paper lantern:]
[portrait: JUNO, happy] Hey! Grab a cup before Rook drinks the whole kettle — I saved you the big mug!
[name: Juno] You know what I keep thinking about tonight, \PN? Not the Plates. Not Voss.
[portrait: JUNO, neutral] Apples. Ordinary autumn apple trees in Verdance.
[name: Juno] My whole life, the flowers in Aunt Elin's garden never dropped a single petal. Sounds pretty until you realize nothing ever gets to rest, either.
[portrait: JUNO, happy] Once we give the Plates back, I want to plant an orchard that turns orange in October, drops its leaves all over my shoes, and sleeps through winter like a normal tree!
[Ogerpon taps Juno's shoulder excitedly and mimics catching a falling leaf in both paws!]
[portrait: JUNO, happy] See? Even Ogerpon wants to jump in a leaf pile! Promise you'll come visit for the first cider press, okay?

[if !KESTREL_FALLEN]
  [Talk to Redeemed Kestrel — leaning against the stone balustrade while Aegislash ("Morwen") floats lazily beside his shoulder and Scizor gently splits chestnuts with one pincer:]
  [portrait: KESTREL, neutral] Don't stare, \PN. Juno threatened to sic Tsareena on me if I skipped supper again.
  [portrait: KESTREL, sad] ...Weird, isn't it? Half a year ago I couldn't imagine waking up without being furious at somebody.
  [portrait: KESTREL, neutral] Ysolde mentioned Gravenmoor's Hospice roof leaks whenever it rains. And Hesper's lantern lens still needs polishing every Tuesday.
  [portrait: KESTREL, smug] Figure once tomorrow's over, maybe I'll finally answer my grandmother's letters in complete sentences — and stop letting you beat me at everything without a rematch schedule.
  [name: Kestrel] Walk out of that arena tomorrow on your own two feet, \PN. Deal?

[Talk to Rook & Tamsin — sharing one stone bench while Rook's Rotom dims its screen to soft hearth-amber and Tamsin's Galvantula snoozes curled neatly across her knees:]
[portrait: ROOK, happy] Tell them, Tam! Tell the future Champion our grand post-Plate business plan!
[portrait: TAMSIN, happy] A plain stone shopfront halfway between Briarwick and Lumen — loom frames by the sunlit windows, Rook's acoustic board in the back, zero Meridian contracts anywhere near the door!
[portrait: ROOK, neutral] And zero livestream metrics! Just real musicians from Saltmere, Dex yelling Fizzbolt flavors out on the sidewalk once he wakes up — because he IS waking up tomorrow — and Rotom taking candid photos strictly when people ask.
[portrait: TAMSIN, blush] Oh, and we're weaving you a proper travel coat, \PN. Plain wool. Zero kingdom colors.

[if CORVIN_FREED]
  [Talk to Corvin — seated quietly on a low step with Toxapex resting calmly beside his boots and Wenlow's Chansey cradling a warm chestnut:]
  [portrait: CORVIN, neutral] Don't look so alarmed, \PN — I am merely observing my colleagues consume sugar at midnight. Strictly clinical field work.
  [portrait: CORVIN, sad] ...Wenlow used to pester me every single week in Mirefen to shut the Ward doors for twenty-four hours, ride down to Ebbmouth Beach, and sit on the sand doing absolutely nothing productive.
  [name: Corvin] Told me I'd probably try to bill the ocean for salt-water irritation.
  [portrait: CORVIN, happy] If your plain sky comes back tomorrow... I think I'll finally take that Sunday off. Bring Chansey. Leave the mask in my coat.

[Talk to Sigrun & Ilsa — standing together near the terrace steps where Salamence lies curled like a giant crimson cat radiating fireplace warmth, Ilsa's earmuffs looped loosely round her neck:]
[portrait: SIGRUN, deadpan] If anyone tells Wyrmrest my Salamence is functioning as a glorified foot-warmer for an Antumbra scholar, I will feed them to Haxorus.
[portrait: ILSA, happy] He likes the quiet, Sigrun. And for the first time in fifteen years, so do I.
[portrait: ILSA, neutral] Whatever happens on the Ring tomorrow, \PN — remember what you're looking at tonight. This is what Velmora looks like without a single Plate telling anyone what color to be.
[portrait: SIGRUN, neutral] And Kaito's over by the rail pretending he isn't tearing up like a proud dojo master. Go say goodnight — get some actual sleep before Valen throws a Lv 100 Zygarde at your head.

[Talk to Kaito — leaning broad-shouldered on the rail beside Lucario, smiling out over the quiet clouds:]
[portrait: KAITO, happy] Look at that bunch, kid. Five kingdoms sitting round one kettle and nobody's reaching for a border map.
[portrait: KAITO, neutral] Whatever tomorrow throws at us, you already won the hard part. Rest your knees.

[Later — Pilgrim's Rest inn windowsill. Captain Edda sits perched on the timber frame holding two steaming tin cups, watching the last stars fade toward Day 7.]
[portrait: EDDA, neutral] Couldn't sleep either, eh, sprog? Here — chamomile, not Larch's kelp sludge.
[portrait: EDDA, happy] Remember I told you I had a long-odds bet riding on Crownhaven? I didn't bet on you wearing the Sovereign's Crown.
[name: Edda] I bet on you walking out of that eighteen-sided gold cage on your own two feet — with your mum's tuning-fork still whole in your pocket.
[portrait: EDDA, neutral] Long odds are the only ones worth taking on this sea. Go catch three hours' sleep. Dawn's coming.
V141 = 15.
```

---

## Day 7 — Dawn Tunnel & **GRAND FINAL: SOVEREIGN VALEN CORRIGAN (`Lv 100` vs. Player Cap `95`!)** (`V141 == 15 → 16`)
`Script: Prismfall::Festival::Draw.set_day(7)`
```
[Dawn inside the echo-filled players' tunnel. Beyond the iron arch roars the thunder of forty thousand voices. Professor Imelda Larch intercepts you just shy of the sunlight, clutching her dark 11-lamp Arbiter Engine board tight beneath one elbow, and straightens your collar with thin, shaking fingers.]
[portrait: LARCH, sad] Look at you. Fifteen years old, carrying a piece of heaven under your sternum, and you STILL forgot to button a warm coat against mountain wind.
[portrait: LARCH, neutral] Listen to me closely, \PN: Aurelian will make his move the moment the match ends. My lamp board is wired into Rook, Magnus, Nyx, and the whole ring — we'll crack his machine wide open from out here.
[name: Larch] Don't let Voss turn you into a part. He is devastatingly good at convincing people to become parts.
[portrait: LARCH, happy] Now go out there and beat the Sovereign of Velmora. I've lived fifty-six years and never once watched someone I love win anything. Show me how it looks.
```
```
[Center of the Meridian Prism Arena. All eighteen Plate pylons hum in slow, rising resonance around the Concordance Ring. Waiting on the sunlit flagstones without his grey glove stands Sovereign Valen Corrigan — iridescent crystal already climbing past his collarbone. Beside him, an emerald aura gathers quietly inside his final Poké Ball.]
[if !VALEN_COLLAPSED]
  [portrait: VALEN, happy] Good morning, \PN. Don't worry about my knees — they stopped listening to me back in AF 295, and I haven't let the Choir hear about it yet.
  [portrait: VALEN, neutral] Come on, then. Give me every ounce of those eighteen roads you walked.
  [name: Valen] Show an old man who held the door for thirty years that there really is another way out!
[elif bond(:SIGRUN) >= 5]
  [Valen watches calmly from a raised stretcher beside the Ring's edge, Ilsa holding his warm hand; Sigrun strides onto the tiles in full crimson dragonhide.]
  [portrait: SIGRUN, neutral] He can't stand on his own anymore, \PN. So you fight his heir for the right to decide Velmora's tomorrow!
[else]
  [Valen watches calmly from his stretcher; giant Brann Holloway steps onto the arena tiles weeping openly beside his rumbling Coalossal.]
  [portrait: BRANN, sad] Last favor my oldest friend ever asked of me, kid. Give me everything you've got — make him proud!

WARNING: GRAND FINAL UNDERDOG CLIMAX! Sovereign Valen fields Lv 98–100 Pokémon (Your Cap: 95)!
Script: Prismfall::Festival.next_match   # Stage :FINAL, :PRISM_ARENA cycling!
# SOVEREIGN VALEN'S PEAK TEAM (Lv 98–100 vs. Player Cap 95 — LOCKED):
#   Bronzong (98) · Lapras (98) · Kingdra (99) · Volcarona (99) · Mega Gallade (99)
#   Ace: Zygarde 50% → Complete Forme (100, Multi-Bar Boss 113_Boss_ValenZygarde.rb!)
# Every Plate cycle: [The shimmering crystal climbs another slow inch up Valen's throat...]
# Zygarde Complete Forme Bark: [bubble: VALEN, sad] "Order, not justice. I chose order — now show me yours!"
```
```
[WIN: Zygarde Complete Forme lowers its towering emerald crest in one slow, solemn bow to you and your exhausted Starter before dissolving cleanly into green light. Sovereign Valen sinks onto one knee on the sunlit flagstones, breathing hard, smiling with pure, unburdened relief as forty thousand citizens erupt to their feet in a deafening roar!]
[portrait: VALEN, happy] ...There it is.
[name: Valen] Hear that sound, \PN? Velmora has a new champion.
V141 = 16. Variable V102 STORY_CHAPTER = 21.
CHAPTER CARD: Chapter 21, "The Shattered Crown & The 18-Plate Chord".
QUEST LOG: "Sovereign" — Step onto the Concordance Ring for the Coronation.
```

---

## Event, Sidequest & Roster Checklist (Chapter 20)
- **All 11 Ch20–21 Sidequests (`16_SIDEQUESTS_AND_BONDS.md`) Hooked:** `CR_OCTAVE_NINTH_VERSE` (`489`), `CR_EIGHTEEN_SHRINES`, `CR_LOST_PROPERTY` (Kestrel's eel receipt), `CR_DELEGATION_DISPUTE`, `CR_MASQUE_INVITES`, `CR_HOLLIS_LEDGER`, `CR_VALENS_ERRAND`, `CR_ACCORD_CHAMPIONS` (Grounds Ladder 12 trainers `Lv 91–94`), `NA_BEDSIDE_MANNER` (Corvin's clinic + Wenlow's empty stool & `pf_wenlow_tin`!), `CB_ILSA_VALEN_OWL` (`:sq_little_owl` + Ilsa↔Sigrun truce!), `CB_ROOK_TAMSIN_RIBBON`.
- **Glassfall Slivers (Final 6 — #95–100!):** Arena Stands · Memorial Garden `489` · Basilica Bell · Spire Scaffold · Sanctum Window · Glassfall Scar `888` child-sized space.
- **EventMons (3):** **Indeedee "Usher"** (`Lv 65`), **Alcremie "Festival"** (`Lv 65`), **Eevee "Amen"** + **Eevium Z** (Octave).
- **Festival Bracket (Player Cap `95` · Full 6-Mon Teams!):**
  - R16 (`Lv 95`): **Juno Hale `J4`** — `Florges "Everbloom" / Ogerpon (if trusted) / Roserade, Whimsicott, Lilligant, Shiinotic, Mega Gardevoir "Veil", Ace: Tsareena "Sweetpea"` *(ZERO phantom Starter-Evo!)* — or Marisol / Anja / Rowan.
  - QF (`Lv 95`): **Kaito Ren Full Veteran Rematch (`FH-5`)** — `Machamp 93, Conkeldurr 94, Hawlucha 94, Mienshao 94, Sawk 95, Mega Lucario 95` (zero Veteran-Swap!).
  - SF (`Lv 95`): **Redeemed Kestrel `K8` (`FH-6`)** — dynamically adapts to `S971` (already bare-handed in `TEAM COMPOST` colors if Day-0 Basilica Crypts Gauntlet cleared; mid-match Gauntlet-rip if `S971 == OFF`), `Aegislash` accepts bare hand, `Mega Scizor` via Morwen's Ring!
  - Grand Final (`Lv 100` vs. Player Cap `95`!): **Sovereign Valen Corrigan** — `Bronzong 98, Lapras 98, Kingdra 99, Volcarona 99, Mega Gallade 99, Zygarde Complete 100`!
