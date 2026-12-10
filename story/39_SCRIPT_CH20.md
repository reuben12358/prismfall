# Script: Chapter 20 — "The Festival of Champions" (Crownhaven · Days 0–7 · Player Cap 95 · Entrants Lv 95 · Grand Final Sovereign Valen Lv 100)

> **Final playable script** for Chapter 20 (**Act V — Sovereign**, 2026-12-07 Story Reboot).
> **Maps:** **Crownhaven** (`480–519`: Basilica Steps, Meridian Prism Arena [floor, stands, Wardens' box, tunnel], Court of Eight Pavilions, Glassfall Memorial Garden `489`, Garden Court, Basilica Square, Sovereign's Sanctum, Concordance Spire scaffold, Festival Grounds, Pilgrim's Rest room, Glassfall Scar `888`).
> **Level Cap & Underdog Law (LOCKED):** **Player Cap is `95`** throughout the entire Festival! **ALL tournament entrants (`R16 Juno J4`, `QF Kaito Ren`, `SF Kestrel K8`) field full 6-Pokémon teams at `Lv 95`!** **The Grand Final Sovereign Valen Corrigan battles at `Lv 100` against your `Cap 95` party** — earning the Champion title as a true underdog legend before Chapter 21 unlocks Cap `100`!
> **Festival Integrity Law:** Original Prismfall cast ONLY inside the Festival bracket (zero sister-game cameos in the tournament; cameos live strictly in optional Glass-rift sidequests).
> **Order:** Follows `story/38_SCRIPT_CH19.md`. Chapter 21 (`40_SCRIPT_CH21.md`, *"The Shattered Crown & The 18-Plate Chord"*) opens immediately on the Coronation Podium!
> **Sources:** `08_ACT_V.md`, `14_WAR_AND_BLESSING.md` Part A, `10_CHOICES_ENDINGS.md` §3, `13_CUTSCENES.md` (`FH-1`–`FH-6`), `15_COMEDY.md` (Ch20 `"The Good Tea"` + Strict No-Jokes Zone from Corvin's warning onward!), `16_SIDEQUESTS_AND_BONDS.md` (`CR_OCTAVE_NINTH_VERSE`, `CR_EIGHTEEN_SHRINES`, `CR_LOST_PROPERTY`, `CR_DELEGATION_DISPUTE`, `CR_MASQUE_INVITES`, `CR_HOLLIS_LEDGER`, `CR_VALENS_ERRAND`, `CR_ACCORD_CHAMPIONS`, `NA_BEDSIDE_MANNER`, `CB_ILSA_VALEN_OWL`, `CB_ROOK_TAMSIN_RIBBON`).

## Conventions
- **Festival Manager:** `Prismfall::Festival.next_match` runs R16 (`Lv 95`), QF (`Lv 95`), SF (`Lv 95`), and Grand Final (`Lv 100` vs. Player Cap `95`), healing automatically between rounds. `Prismfall::Festival::Draw.set_day(n)` sets Days `0–7`.
- **Portrait Cast:** All 18 Wardens, Valen (gloveless crystal arm), Voss, Kestrel, Juno, Ilsa (earmuffs off after `:sq_little_owl`), Larch, Calla, Edda, Rowan & Teo (by flag), Morwen (echo), plus 1-portrait side cast: Envoy Okoro (`OKORO`), Chancellor Hollis (`HOLLIS`), Carol & Vesper (`CAROL`, `VESPER`), Queen Maelis (`MAELIS`).
- **Plain `[name: X]`:** Hierophant, Prism Choir, Saltmere Players, Festival Crowd, Grounds Ladder challengers, Sanctuary Physician.
- **Counter `V141` (`CH20_STEP`):** `0` Day 0 Arrival · `1` Draw & `:ch20_colors` · `2` Day 1 Ceremony & Vision (`S156`) · `3` Day 2 R16 Juno (`J4`, Lv 95) · `4` Garden Court · `5` Day 3 Exhibitions, Pavilions & Okoro (`:ch20_envoy`) · `6` Day 4 QF Kaito Ren (`FH-5`, Lv 95) · `7` Day 5 `"The Good Tea"` & Corvin's Warning · `8` Night of Masques (`S157`), Ilsa↔Sigrun & Rook↔Tamsin · `9` Calla (`:ch20_calla`) · `10` Valen's Audience (`:ch20_audience`, `S158`) · `11` `"Little Owl"` (`:sq_little_owl`) · `12` Interlude V (Valen) · `13` Day 6 SF Kestrel (`K8`, `FH-6`, Lv 95) · `14` Morwen's Letter & Basilica Roof · `15` Eve of the Final · `16` Day 7 Dawn Tunnel & **GRAND FINAL: Sovereign Valen (`Lv 100` vs. Cap `95`!)** (`V102 = 21`).
- **State Set Here:** `S155 CH20_VEIL_GATE_OPEN` stays **OFF**; `S156 CH20_CEREMONY_DONE`, `S157 CH20_MASQUES_DONE`, `S158 CH20_AUDIENCE_DONE`, `V114 KESTREL_STAGE = 5`, `V119 INTERLUDE_ACTIVE = 5 → 0`. Keys: `:ch20_colors`, `:ch20_envoy`, `:ch20_calla`, `:ch20_audience`, `:sq_little_owl`. Game Over: `GO_EARLY_CROWN`. Key Item: `MORWEN'S LETTER`.
- **Strict No-Jokes Zone:** Ceremony Vision (`V141 1 → 2`), and **permanently from Corvin's Day 5 warning (`V141 7`) through the Grand Final and all of Chapter 21!** `"The Good Tea"` (Day 5 morning) is the final laugh before the climax.

---

# CHAPTER 20 — "The Festival of Champions"

**Chapter start:** `V102 = 20`, `V141 = 0`.
`Script: Prismfall::Festival.start` · `Script: Prismfall::Festival::Draw.set_day(0)`

---

## Day 0 — Arrival, Consent Banners & The Draw (`V141 == 0 → 1`)
```
(Crownhaven above the clouds: white stone, chiming bells, and eighteen tall silk banners rippling down the promenade. At the caldera's center gleams the brand-new Meridian Prism Arena — eighteen-sided gold and crystal.)
[portrait: TAMSIN, happy] You made it! Look up — all eighteen! I finished Dread last night!
[name: Tamsin] My fingers are pinched raw. Don't look at my fingers.
[portrait: TAMSIN, neutral] Watch their colors tomorrow morning, though.
[name: Tamsin] I wove truth-thread into every hem. You'll see who's ready to let go.
```
- **Tamsin's Eighteen Consent Banners (Day 1+):** Each Warden's banner hangs **white** (consents to Return) or **grey** (refuses), letting you inspect the continent's exact readiness before Arceus!
- **The Veil Gate Stays Shut (`S155 = OFF`):** On the Basilica steps, Chancellor Hollis pleads (*"Just one night, Archseer!"*); Archseer Dask refuses (*"The Glass is leaking already. I won't open a door in a cracking wall."*).
- **City Sidequests Open (`16_SIDEQUESTS_AND_BONDS.md`):**
  - **`CR_EIGHTEEN_SHRINES`:** Visit Crownhaven's eighteen Plate shrines to hear the original AF 0 Concordance vows.
  - **`CR_LOST_PROPERTY`:** Court of Eight Pavilions lost-property tent — every single day its sole logged item is **Kestrel's smoked-eel receipt from Ebbmouth**!
  - **`CR_DELEGATION_DISPUTE`:** Quiet a heated pavilion clash between Isenmar, Ashkaar, and Ossaria stewards.
  - **`CR_HOLLIS_LEDGER`:** Uncover Hollis's secret Accord-Meridian financing ledger in the Basilica clerk's office.
  - **`CR_VALENS_ERRAND`:** Deliver a quiet unsigned bouquet of sea-thrift to the Glassfall Memorial for Sovereign Valen.

### Basilica Steps at Dusk — **The Draw (`CHOICE :ch20_colors`, `V141 == 0 → 1`)**
```
(Sixteen entrants form a crescent before the Hierophant's crystal bowl. Your name is read third: "The Unimprinted. Of —" — the bowl pauses, waiting for a kingdom's banner.)
[portrait: MAELIS, neutral] Wear Elowen's green. The forest remembers its friends.
[name: Zenith Councillor] Zenith offers its white coat. Meridian backs bright talent.
[portrait: NYX, smug] Nadir's black, sweetheart. Independent now. Wear it anyway.
[portrait: LARCH, neutral] Or none at all. Check page nine of the Accord Charter.
[name: Larch] "The Unsworn." Nobody has claimed it in sixty years. Still legal.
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
(Dusk. Forty thousand people pack the Meridian Prism Arena. Eighteen Prism Choir cantors rise in the white loft, singing the counting rhyme as all eighteen Wardens descend the Sovereign's Stair in exact Reboot Gym Order!)
```
1. **Kaito Ren** *(Fist)* · 2. **Dorian Pell** *(Blank — sweeping four-side bow)* · 3. **Tamsin Loom** *(Insect — sewing pins still on her cuff)* · 4. **Marisol Reyes** *(Splash)* · 5. **Rook Calder** *(Zap — cracked cradle; Meridian guard carries it if `:ch16_rook == :leak_now`)* · 6. **Sahar Ostrand** *(Earth)* · 7. **Corvin Mott** *(Toxic — carrying Wenlow's bandage tin inside his coat; Choir porter if not `CORVIN_FREED`)* · 8. **Brann Holloway** *(Flame)* · 9. **Juno Hale** *(Meadow)* · 10. **Anja Sorrel** *(Icicle)* · 11. **Odessa Gale** *(Sky)* · 12. **Ilsa Marr** *(Mind)* · 13. **Bastian Ore** *(Stone — leaning on Pip)* · 14. **Ysolde Ashgrave** *(Spooky)* · 15. **Magnus Strade** *(Iron — under guard if `MAGNUS_EXPOSED`)* · 16. **Nyx Calloway** *(Dread)* · 17. **Celestine Aubade** *(Pixie)* · 18. **Sigrun Ashfall** *(Draco)*.

```
(At the Concordance Ring's center stands Sovereign Valen in ceremonial white, Crown on his brow. Slowly, deliberately, he strips off his left grey glove.)
(Crystal gleams from wrist to shoulder in eighteen prismatic colors. Forty thousand throats make one stunned, wordless sound.)
(The Ring ignites. The sky ripples like glass water.)
[anim: PC chest-shard flares bright white; full-screen fade to white; 60f hold]
(In blinding white hangs an immense eighteen-spoked wheel — every socket empty. One luminous eye opens.)
[name: ???] ...Little light.
[name: ???] You have carried me far.
[anim: snap back to stands floor; Juno steadying your head]
(Below on the Ring, Valen stares straight up at your seat. Beside the pylons, Ilsa pulls her earmuffs down an inch — and flinches violently at what she hears inside her father's mind.)
Switch S156 CH20_CEREMONY_DONE = ON. V141 = 2.
```
- **Rook's Jumbotron Leak (if `:ch16_rook == :hold`):** Every arena screen hijacks instantly to Spire's vault tape showing **Sabine Kroll** swiping a Meridian keycard! Voss never blinks (*"Rogue contractor. Inquiry ongoing."*), while Envoy Okoro underlines one fierce line in her notebook!
- **Gift EventMon:** Arena usher gifts **Indeedee "Usher"** (`Lv 65`, Psychic Surge).

---

## Day 2 — Round of 16 (`Lv 95`, Cap `95`): **Juno Hale `J4`** (`V141 == 2 → 4`)
`Script: Prismfall::Festival::Draw.set_day(2)` · `Script: Prismfall::Festival.next_match` *(Player Cap `95` · Full 6-Mon Opponent `Lv 95`!)*
- **Canonical Default — `Juno Hale` (`J4`, Lv 95):**
  ```
  [portrait: JUNO, happy] Look at us, \PN. We started on Ferrow's foggy dock!
  [name: Juno] Eighteen roads later, let's see who's grown more!
  # Full 6-Mon Team (Lv 95): Starter-Evo (93), Whimsicott (94), Lilligant (94), Shiinotic (94),
  #   Mega Gardevoir "Veil" (95 — Rowan's ring answering her!), Ace: Tsareena (95)
  #   (+ Ogerpon fighting proudly on Juno's squad if OGERPON_TRUSTED!)
  ```
  - **Mega Evolution Bark (`Gardevoir "Veil"`):** `[bubble: JUNO, happy, sparkle] "...Oh! There you are, Veil!"`
- **Dynamic Choice Swaps (`10_CHOICES_ENDINGS.md` §3):** **Marisol** *(Right of Grievance if Teo died & Bond ≤ 2: "Let's see you run past ME.")* · **Anja** *(if `ANJA_EXPOSED`: "Ice remembers.")* · **Rowan "the Gardener"** *(if spared with Mercy + High Hollow; Juno yields her seat: "One last garden, child. Then no more masks.")*.
- **Other R16 Highlights (`FH-1`, `FH-3`, `FH-4`):** Kestrel advances with his Gauntlet blazing; Valen advances; Kaito advances; Sigrun advances.

### Garden Court Beat (`V141 == 3 → 4`)
```
[if ROWAN_ALIVE]
  (Juno and Rowan sit one person's width apart on a quiet garden bench.)
  [if TEO_SAVED]
    [portrait: TEO, neutral] (lifting his glassed fingers) I heard everything while Fixed.
    [name: Teo] (to Rowan) You sat beside me every night. I heard every word.
    (Rowan drops to the grass weeping; Juno reaches out and takes his hand for the first time since Ironreach.)
  [else]
    [portrait: JUNO, sad] Corvin says the Fixed still dream. I'm choosing to believe him.
    (She takes Rowan's hand slowly, as if either of them might break.)
[else]
  (Juno sits alone holding a pressed Bride Tree lily, silently sliding over to leave you room.)
V141 = 4.
```

---

## Day 3 — Exhibitions, Pavilions, Wenlow's Empty Seat & Envoy Okoro (`V141 == 4 → 5`)
`Script: Prismfall::Festival::Draw.set_day(3)`
- **`CR_OCTAVE_NINTH_VERSE` — The Eevee Octave (`489` Memorial Garden):** After helping Carol and all seven road singers, **Vesper Lindqvist** challenges you to the 8-Eeveelution Z-Move Gauntlet + Eevee **"Amen"** (`Extreme Evoboost`), awarding an **Eevee** and **Eevium Z** (woken by your Cragholm Warden's Ring!).
- **Exhibitions & Festival Grounds:**
  - **Pageant Bout** (Dorian & Rook duet for the cameras), **Ebb Guild Exhibition** (Marisol while Teo heckles happily if `TEO_SAVED`), **Juno's Garden Match** (if swapped out of R16).
  - **`CR_ACCORD_CHAMPIONS` (Grounds Ladder — 12 Challengers, `Lv 91–94`):** One original champion hopeful per kingdom pavilion (Weaver Maud, **Glacier-Scout Sten** `[GLACIER_SCOUT,Sten]`, Streamer Kiri, Foreman Dunmore, Moon Broker Silas, Wyrm Rider Tova, Lamp-Runner Tansy, Well-Keeper Nasim, Lantern Acolyte Osric, Embalmer Thessaly, Wardguard Aldous, Cantor Anselm).
  - **Gift EventMon:** Sweets stall gifts **Alcremie "Festival"** (`Lv 65`, Sweet Veil).
  - **Sliver Exchange Tier 100** at Larch's stall (final 6 Glassfall Slivers hidden in Arena Stands, Memorial Garden, Basilica Bell, Spire Scaffold, Sanctum Window, and Glassfall Scar's child-sized space!).
  - **`CR_MASQUE_INVITES`:** Help Dorian quietly slip secret banned-play invitations to trusted Wardens & guests without alerting Hollis's clerks!

### **`NA_BEDSIDE_MANNER` — Corvin's Pavilion & Wenlow's Empty Seat (`pf_wenlow_tin` Tribute!)**
```
(Outside Nadir's black-cloth pavilion, Dr. Corvin Mott treats bruised Festival Pokémon beside a tidy camp table. Placed beside his chair sits one extra empty wooden stool — with Wenlow's dented bandage tin (pf_wenlow_tin) and an untouched mug of warm MooMoo Milk resting neatly upon it.)
[if CORVIN_FREED]
  [portrait: CORVIN, neutral] Keep moving, \PN. Don't look so tragic.
  [portrait: CORVIN, sad] He always wanted to see Crownhaven's lanterns.
  [name: Corvin] So I saved him the best seat on the terrace.
  (You gently set a fresh Festival ribbon beside the dented tin. Corvin's gloved hand rests on it one quiet second before he straightens.)
  [portrait: CORVIN, neutral] Right. Help me bandage this Hawlucha before I bill you ₽0.
```

### Concert Tent — **Envoy Delphine Okoro (`CHOICE :ch20_envoy`, `V141 == 4 → 5`)**
```
[portrait: OKORO, neutral] The Concert sent me to decide Severance — quarantine forever.
[name: Okoro] They call the Bleed a contagion. Prove otherwise, or I sign the seal.
# Proof requires 2 of 3: LARCH PAPERS · ARBITER BLUEPRINTS · Dreaming-Fixed proof (TEO_SAVED or CORVIN_FREED)!
[if 2 of 3 proofs]
  > Present the evidence. (proof)
    Script: pf_choose(:ch20_envoy, :proof)   # ENVOY_PERSUADED = true!
    [portrait: OKORO, neutral] [emote: dots] ...Caused. Not caught. Therefore curable.
    [name: Okoro] I will write against Severance. The Concert reads what is written.
[always]
  > Plead with her. (plea)
    Script: pf_choose(:ch20_envoy, :plea)
    [portrait: OKORO, sad] I believe you. I still have to draft Severance.
V141 = 5.
```

---

## Day 4 — Quarterfinal (`Lv 95`, Cap `95`): **KAITO REN'S 180-HOUR FULL-CIRCLE REMATCH (`FH-5`, `V141 == 5 → 6`)**
`Script: Prismfall::Festival::Draw.set_day(4)` · `Script: Prismfall::Festival.next_match`
*(Cutscene **`FH-5`** from `story/13_CUTSCENES.md` §12 — deliberately mirrors Chapter 1's **`KAI-1`** shot-for-shot, then breaks the pattern!)*
```
(Prism Arena shifts to :COLOSSEUM stone! Walking out to the chalk line comes your Gym 1 Cap-20 mentor — Kaito Ren. Standing behind him are ALL his veteran heavyweights: Machamp, Conkeldurr, Hawlucha, Mienshao, veteran Sawk — and towering calmly at Kaito's right hand, evolved from the little Aura-flinching Riolu of Chapter 1, stands LUCARIO! Beside Kaito's ringside bench, his faithful Breloom crosses its arms, cheering!)
(Kaito looks straight at your hip: all eighteen seals glowing in one harmonic chord. His hand touches the five Poké Balls on his belt — and drops empty. ZERO Veteran-Swap recalls!)
[portrait: KAITO, happy] Zero seals to eighteen, kid. No trainees today.
(Veteran Sawk snaps its black belt tight with a resonant Sturdy flash! Beside it, Lucario meets your eyes with steady, fearless cyan Aura.)
[portrait: KAITO, neutral] After Marrowgate, you're the only one I owe an honest fight.
[portrait: KAITO, angry] No holding back! Stand up one more time, kid!
# Full 6-Mon Veteran Squad (Lv 95, Cap 95 — LOCKED):
#   Machamp (93) · Conkeldurr (94) · Hawlucha (94) · Mienshao (94)
#   Sawk (95, Sturdy — the exact Ch1 veteran!) · Ace: Mega Lucario (95 — Ch1's Riolu grown up!)
```
- **Mega Evolution Bark (`Mega Lucario`):** `[bubble: KAITO, happy, sparkle] "Look at him now! Not afraid of a single locked gate!"`
- **Post-Match:** Kaito laughs breathlessly, clasping your shoulder: *"A fist is a promise. Go finish what we started."*
- *(Conditional QF Swaps per `10_CHOICES_ENDINGS.md` §3: **Sigrun** [if Ashkaar broken or deep Ruin], **Ysolde** [if `KESTREL_FALLEN`], **Odessa** [5+ close Bonds Harmony draw], or **Celestine** — with Kaito still spotlighted in the opposite QF highlight!)*
- `V141 = 6.`

---

## Day 5 — `"The Good Tea"`, Night of Masques, Ilsa↔Sigrun, Rook↔Tamsin, Valen's Audience & Interlude V (`V141 == 6 → 12`)
`Script: Prismfall::Festival::Draw.set_day(5)`

### Morning — **Comedy Scene Ch20: `"The Good Tea"`** (`15_COMEDY.md` §4 — FINAL JOKE UNTIL EPILOGUE!)
```
[portrait: LARCH, neutral] Sovereign. I brought — it's foolish — kelp tea.
[portrait: BRANN, panic] [emote: sweat] (mouthing frantically) Don't.
(Valen drains the entire steaming cup without blinking.)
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
  [portrait: CORVIN, neutral] I've been treating Valen privately. Don't tell the Accord.
[else]
  [name: Sanctum Physician] The Accord thinks he's resting. He isn't.
[speaker] He has weeks, maybe days. He's holding eighteen Plates quiet with his own bones.
[speaker] He'll fight you in that Grand Final on whatever's left.
V141 = 7.
```

### Basilica Square at Night — **The Night of Masques: *The Gilded King*** (`V141 == 7 → 8`, `S157`)
```
(Lantern-lit timber planks in Basilica Square beneath a bold banner: THE GILDED KING — BY ANSEL CREWE — FIRST PERFORMANCE IN 248 YEARS. Dorian Pell steps to the apron — and for the very first time in the game, drops every theatrical flourish.)
[portrait: DORIAN, neutral] Ladies, gentlemen, assorted crowns, and one nervous Chancellor.
[portrait: DORIAN, happy] Tonight I drop the mask. Tonight we tell the truth.
(The Saltmere Players enact the Blight, King Aurelius's Gilded Chain, Arceus breaking itself, and Aurelia drowning! In Act II, Understudy toddles proudly onstage as infant Princess Maren — earning a thunderous standing ovation at last!)
[portrait: CELESTINE, sad] (voicing Maren from the wings, unable to lie)
[name: Celestine] I broke my father's chain and drowned my father's city.
[name: Celestine] Both are true. I would break the chain again.
(Chancellor Hollis marches Wardguard to the steps — Kaito steps calmly across the stair beside Lucario, flanked by Teo's dock-strikers if TEO_SAVED!)
[portrait: KAITO, neutral] It's a play, Chancellor. Sit down. You might learn something.
(The Wardguard holds. Onstage, the actor in crimson velvet lifts a painted wooden chain toward the sky!)
[name: Gilded King (actor)] If heaven will not kneel, then mortals will build a chain!
(Every face in the square turns toward Meridian's box. Aurelian Voss stands alone and applauds warmly.)
[portrait: VOSS, happy] Bravo! They finally cast the king correctly.
Switch S157 CH20_MASQUES_DONE = ON. V141 = 8.
```

### Backstage & Wardens' Corridor — **Ilsa ↔ Sigrun Truce & Rook ↔ Tamsin Ribbon**
- **`CB_ILSA_VALEN_OWL` (Part 1 — Ilsa & Sigrun's Backstage Truce):**
  ```
  (Behind the painted flats stand Valen's estranged daughter and Valen's chosen dragon-heir, forced into the same narrow alcove.)
  [portrait: SIGRUN, neutral] You wrote me at Wyrmrest. Sounded like a tax notice.
  [portrait: ILSA, neutral] You flew into your father's war anyway.
  [portrait: SIGRUN, sad] Both our fathers loved crowns more than daughters, didn't they?
  (Ilsa looks at her for one quiet heartbeat — then slips her earmuffs off and lets them hang round her neck.)
  [portrait: ILSA, sad] ...Walk with me to the Sanctum tonight. Please.
  [portrait: SIGRUN, neutral] Try and stop me.
  ```
- **`CB_ROOK_TAMSIN_RIBBON` (Rook & Tamsin's Slow-Burn Payoff):**
  ```
  (Quiet stone hall outside the Wardens' lounge. No Rotom drone. No crowd. Rook wears a plain dark hooded jacket; Tamsin steps close, her fingers trembling only slightly, and pins a hand-woven moth-silk ribbon neatly onto his collar.)
  [portrait: TAMSIN, blush] There. No sponsor logo. Just silk. Sorry if it's crooked—
  [portrait: ROOK, happy] Best merch I've ever worn. Not filming it. Just keeping it.
  [portrait: TAMSIN, happy] Come back after Day Seven, Rook. We're opening a real studio.
  ```

### Crowd Edge — **Calla Wren (`CHOICE :ch20_calla`, `V141 == 8 → 9`)** *(if `:ch16_rook == :hold` or `MAGNUS_KEPT_FAITH`)*
```
[portrait: CALLA, sad] I scanned you on Ferrow's dock. Sent Voss your life for months.
[name: Calla] Let me do one right thing. I have partial Arena Engine schematics for Larch.
[name: Calla] I can slip back into Spire for the full set tonight.
> Shelter her on Edda's boat. (shelter)      # 1 Engine crack, Calla lives! RES +1
> Send her back for full schematics. (send_back)  # 2 Engine cracks, Kroll catches her on the stairs. RES -2
> Turn her away. (turn_away)                 # MERIDIAN +1
Script: pf_choose(:ch20_calla, <choice>)
V141 = 9.
```

### Sovereign's Sanctum — **Valen's Private Audience (`CHOICE :ch20_audience`, Authored PC Speech #3, `V141 == 9 → 10`, `S158` — Key Event 2)**
```
(Candlelight and a narrow camp bed — no throne. Valen rests his gleaming crystal arm on a cushion.)
[portrait: VALEN, neutral] Sit. I won't defend myself. I will explain.
[portrait: VALEN, sad] Morwen didn't cause AF 290. I let them blame her to keep the realm calm.
[name: Valen] I chose a continent over one woman's name. I hate that I'd do it again.
[portrait: VALEN, neutral] When you beat me on Day Seven, I will crown you Sovereign.
[name: Valen] Your Legend shard will mend the Crown and hold the Plates silent a century.
[portrait: VALEN, sad] [emote: dots] You'll be... very lonely. I'm sorry. I see no other door.
> "There's another door. The Hymn. We give them back." (return)
  Script: pf_choose(:ch20_audience, :return)   # VALEN +2, RES +1
  \pf[PLAYER,neutral] There's another door. The Hymn. We give them back.
  [portrait: VALEN, angry] Let eighteen cities go dark? Rimeholt drown? Verdance wither?!
  [if has THE HYMN OF RETURN]
    \pf[PLAYER,neutral] "Not chained, not broken, not bought: given back, as a gift is found."
    [portrait: VALEN, shocked] ...Maren wrote that. I thought it was only a poem.
> "Then I'll wear it. Somebody has to." (keep)
  Script: pf_choose(:ch20_audience, :keep)     # VALEN +3
  \pf[PLAYER,neutral] Then I'll wear it. Somebody has to.
  (Valen weeps once, silently, without hiding his face.)
> "Nobody decides that for me." (refuse)
  Script: pf_choose(:ch20_audience, :refuse)   # VALEN +1
  \pf[PLAYER,angry] Nobody decides that for me.
  [portrait: VALEN, happy] Good. Decide it yourself on Day Seven.
Switch S158 CH20_AUDIENCE_DONE = ON. V141 = 10.
```
- **☠ `GO_EARLY_CROWN` ("Early Crown"):** Valen stands too fast, trembling, offering to crown you tonight to spare hurting you in the Final. Let him despite Ilsa's warning → `Prismfall.game_over(:GO_EARLY_CROWN)` (*"The Crown was whole for one second. Then it was Meridian's."*). Refuse → Valen lowers it (*"Tomorrow. Properly."*).

### Outside the Sanctum — **`"Little Owl"` (`:sq_little_owl` / `CB_ILSA_VALEN_OWL` Part 2, `V141 == 10 → 11`)**
```
[if Ilsa's quest / bond >= 4]
  (Ilsa stands at the door without her earmuffs, Sigrun steady at her shoulder.)
  [portrait: ILSA, neutral] You chose a country over a daughter, Father. Fine.
  [name: Ilsa] Then save it without making another child pay the invoice.
  [portrait: VALEN, sad] [emote: dots] ...Little owl.
  (Ilsa sits beside him on the camp bed and takes his warm right hand. Sigrun leans quietly by the hearth. Both daughters stay through his final night.)
  Script: pf_choose(:sq_little_owl, :reconciled)   # ILSA_RECONCILED = true!
[else]
  (Across the hall, Ilsa keeps her earmuffs on and turns away.)
  Script: pf_choose(:sq_little_owl, :refused)
V141 = 11.
```
- *(Optional Midnight Exhibition: **Morwen's Echo** [`ECHO_MORWEN`] if `KESTREL_YSOLDE_RECONCILED` & `:ch15_kestrel == :resolve`: *"Little one. Let me see what I bought... Good value."*)*

### **INTERLUDE V — "The Last Night" (`V119 = 5 → 0`, Playable as Valen, `V141 == 11 → 12`)**
Walk slowly across the candlelit Sanctum as one-armed Valen. Inspect the desk to write three letters (**To Ilsa** — torn up peacefully if `ILSA_RECONCILED` as she sleeps under his coat!; **To Kestrel** — *"Be better at this than I was"*; **To Whoever Wears It Next** — *"It's heavier on the second day"*). Then inspect the glowing green **Zygarde Cell** on the sill:
```
[portrait: VALEN, neutral] Order, not justice. I chose order. Was I wrong?
(The single Zygarde Cell pulses quietly once in the dark as dawn breaks.)
V119 = 0. V141 = 12.
```

---

## Day 6 — Semifinal (`Lv 95`, Cap `95`): **REDEEMED KESTREL `K8` (`FH-6`) & Morwen's Letter** (`V141 == 12 → 15` — Key Event 3)
`Script: Prismfall::Festival::Draw.set_day(6)` · `Script: Prismfall::Festival.next_match` *(Player Cap `95` · Kestrel Full 6-Mon `Lv 95`!)*
- **Redeemed Kestrel `K8` (Cutscene **`FH-6`**, `13_CUTSCENES.md` §12):**
  ```
  (Kestrel opens with Voss's glowing Meridian Resonance Gauntlet snapping artificial gold across the field tiles. Beside him, his evolved Aegislash ("Morwen") shudders back two steps — steel rings ringing in sharp protest — refusing his gloved grip!)
  (Kestrel stares at the glowing metal, then at his mother's blade. His jaw locks. With his bare right hand, he RIPS the latches open, tears the Gauntlet clean off his wrist, and hurls it spinning off the arena floor into the outer moat!)
  [portrait: KESTREL, angry] Ten months ago I told you I don't do fair fights!
  [name: Kestrel] Turns out I lied! If I beat you, I beat YOU!
  (Instantly, Aegislash chimes in pure radiant gold — gliding forward to settle its hilt cleanly into Kestrel's bare palm for the very first time!)
  (High above, the arena scoreboard flickers — replacing MERIDIAN CONCORD beside Kestrel's name with TEAM COMPOST, submitted quietly by Kestrel himself that morning!)
  [if :ch18_kestrel_ring == :give_now]
    (Kestrel raises Morwen's Keystone Ring; Scizor erupts in prismatic Mega light!)
    [portrait: KESTREL, sad] Mum. Just this once. Answer me.
    [portrait: KESTREL, neutral] ...She'd have hated that Gauntlet.
  # Full 6-Mon Team (Lv 95): Staraptor (93), Mismagius (94), Houndoom/Gyarados (94),
  #   Starter-Evo (94), Mega Scizor (95, if given ring!), Ace: Aegislash "Morwen" (95)!
  ```
- **Fallen Kestrel Variant (`KESTREL_FALLEN`):** Keeps the Gauntlet locked on until it overloads and scorches his wrist; Meridian medics haul him off into the Engine beneath the floor for Ch21.
- **Hidden Pre-Festival Dual-Timeline Encounter (`Map 485` Basilica Crypts `[18, 32]`, secluded stone catwalk behind Princess Maren's Tomb — BEFORE Festival Day 1 Starts; Kestrel vanishes once the opening bells ring!):** If the player beat K1 (`6v6`), remained undefeated across K1–K7, reached `Bond >= 6` with Kestrel, and discovers Kestrel hidden down in the **Basilica Crypts (`Map 485`, `[18, 32]`)** **before Day 1 Opening Ceremony (`!S156 && V141 < 2`)**, Kestrel — having read the unredacted AF 290 Morwen Vane inquest record in the Crypts and refusing to stand on Voss's opening-day dais in Meridian's colors — settles the score in the dark (`117_Boss_KestrelK5Memory.rb`, **ALL Lv 100** against your Cap 90–95 squad):
  - **Stage 1A 9-Beat Opening & Phase 1 (`1A → 1B → 1C → 1D → 1E`, ALL Lv 100 Present vs. Past K1 Snapshot):** Opens with *"Kestrel wants to settle the score once and for all!"* → Kestrel sends out Absol & Scizor (zero Poké Ball throw) → player sends out leads → `:PRISM_ARENA` Field Effect → Entry Abilities → Kestrel opening dialogue → **Resonance Guard** battle-start aura VFX (`+1 Def / +1 SpD` across his side). Seamless 2-mon cuts between Present `:PRISM_ARENA` (Doubles) and Past `:MEADOW` (**Past Kestrel** Singles, exact K1 snapshot), with on-platform post-stage dialogue after every stage and target-centered prism-shard VFX on shield breaks.
  - **Mid-Gauntlet Shatter CG (`pf_kestrel_gauntlet_shatter.png`):** Full-screen art stays on screen (no portrait, no black cut, zero narration) while Kestrel speaks directly over it, followed by an animated 6-orb Mega/Poké Ball surge firing converging beams into the cracking gauntlet.
  - **Phase 2 (`6v6 SINGLES · Resonance Overdrive`, ALL Lv 100):** All 6 of Kestrel's Pokémon (`Absol, Scizor, Salamence, Alakazam, Mawile, Ace Gallade` — all Lv 100!) emerge in base form holding 6 distinct Z-Crystals, then immediately execute a live **Mega Evolution (`:MEGAEVOLUTION2`) + tailored Stat Boost** special action on entry (with Ace Mega Gallade's Rift Shield shattering on break). Awards Morwen's `:LIFEORB` (`S971`) **before the Festival begins** so you carry her spark onto the Festival stage (and unlocks `END_GOLDEN_DAWN`). Once Festival Day 1 starts (`S156`), Kestrel is gone from `[18, 32]`, leaving only six scorch-rings and a torn strip of Meridian black cloth beside the water.
- **Morwen's Sealed Letter (`V141 == 13 → 14`):** Ysolde walks onto the arena floor before forty thousand silent spectators and hands Redeemed Kestrel Morwen's sealed letter. Sitting on the tunnel bench, he opens it aloud:
  > *"Kestrel. I didn't fail. I chose. There was a child in the light and I was nearest, and I'd have wanted someone to choose you. Be the kind of Vane that's nearest when it matters. I love you more than my seat, more than my name, more than my Plate. — Mum."*
  - `[portrait: KESTREL, sad] ...Then you take Valen. Take him for both of us.` *(If PC still held Morwen's Ring, give it to him here!)*
- **Other SF Highlight (`FH-2`) & Basilica Roof:** Valen defeats Sigrun (*"He beat me with an arm made of glass... He did it so I wouldn't wear it, didn't he."*).
- **Eve of the Final (`V141 == 14 → 15`):** At Pilgrim's Rest, Edda sits on your sill with two warm cups (*"I bet on you walking out of that arena on your own feet. Long odds are the only ones worth taking."*).

---

## Day 7 — Dawn Tunnel & **GRAND FINAL: SOVEREIGN VALEN CORRIGAN (`Lv 100` vs. Player Cap `95`!)** (`V141 == 15 → 16`)
`Script: Prismfall::Festival::Draw.set_day(7)`
```
(Dawn in the players' tunnel. Forty thousand voices roar beyond the iron arch. Professor Larch stops you gently, clutching her dark 11-lamp Engine board under one arm, and straightens your collar with shaking fingers.)
[portrait: LARCH, sad] You're fifteen, carrying a piece of heaven, and forgot a warm coat.
[portrait: LARCH, neutral] Don't let Voss make you a part. He's very good at parts.
[portrait: LARCH, happy] Go win. I've never seen anyone I love win anything.
```
```
(Center of the Meridian Prism Arena. Eighteen Plates hum around the Concordance Ring. Sovereign Valen waits without his glove — shimmering crystal already climbing past his collarbone.)
[if !VALEN_COLLAPSED]
  [portrait: VALEN, neutral] Come on, then.
  [name: Valen] Show me there is another door.
[elif bond(:SIGRUN) >= 5]
  (Valen watches from a stretcher at the Ring's edge; Sigrun steps out in full dragonhide.)
  [portrait: SIGRUN, neutral] He can't stand anymore. So you fight me for the Crown.
[else]
  (Valen watches from his stretcher; Brann steps forward weeping openly beside Coalossal.)
  [portrait: BRANN, sad] Last thing he asked of me, kid. Give me everything you've got.

WARNING: GRAND FINAL UNDERDOG CLIMAX! Sovereign Valen fields Lv 98–100 Pokémon (Your Cap: 95)!
Script: Prismfall::Festival.next_match   # Stage :FINAL, :PRISM_ARENA cycling!
# SOVEREIGN VALEN'S PEAK TEAM (Lv 98–100 vs. Player Cap 95 — LOCKED):
#   Bronzong (98) · Lapras (98) · Kingdra (99) · Volcarona (99) · Mega Gallade (99)
#   Ace: Zygarde 50% → Complete Forme (100, Multi-Bar Boss 113_Boss_ValenZygarde.rb!)
# Every Plate cycle: "The crystal climbs higher up Valen's throat..."
# Zygarde Complete Forme Bark: [bubble: VALEN, sad] "Order, not justice. I chose order."
```
```
(WIN: Zygarde bows once and withdraws into emerald light. Valen sinks onto one knee, smiling gently, breathing hard as forty thousand spectators erupt to their feet!)
[portrait: VALEN, happy] Velmora has a new champion.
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
  - R16 (`Lv 95`): **Juno Hale `J4`** (or Marisol / Anja / Rowan)
  - QF (`Lv 95`): **Kaito Ren Full Veteran Rematch (`FH-5`)** — `Machamp 93, Conkeldurr 94, Hawlucha 94, Mienshao 94, Sawk 95, Mega Lucario 95` (zero Veteran-Swap!)
  - SF (`Lv 95`): **Redeemed Kestrel `K8` (`FH-6`)** — tears off Gauntlet, `Aegislash` accepts bare hand, `Mega Scizor`, `TEAM COMPOST`!
  - Grand Final (`Lv 100` vs. Player Cap `95`!): **Sovereign Valen Corrigan** — `Bronzong 98, Lapras 98, Kingdra 99, Volcarona 99, Mega Gallade 99, Zygarde Complete 100`!
