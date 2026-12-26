# Script: Chapter 10 — "The Bloom That Won't Die" (Root Road, Verdance, Bride Grove, Gym 9 Juno Hale; J3)

> **SUPERSEDED (2026-12-26).** This is the story before the December reboot: do not build, cite or review from it. The built story is `story/50` to `70_REBOOT_SCRIPT_*.md`; the story that ships is v8 (`CANON.md` section 3). See `CANON.md` at the repository root.

> **Levels and caps** in this script are from when it was written (the 12-07 reboot); the game's are in `design/LEVEL_CURVE.md` and `pbs/trainers.txt`.

> **Final playable script** for Chapter 10 (**Act III — Fault Lines**, 2026-12-07 Story Reboot).
> **Scope:** Act III Opener, **The Root Road** (`692` The Tailings, `680` The Rootdeep & Lift Road, `690` Lanternroot, `681` Prism Falls, `693` The Briarway; optional `684/685` Grudgestone Quarry, `688` Echo Coliseum), Standing Branch (`698` Hollow Sanctuary or `699` Meridian Black Site), **Verdance** (`280–289, 294–296`), **The Bride Grove** (`708` — Juno's trial, **Ogerpon** & **The Loyal Three**), **Heartgarden Gym** (`290–293, 297` — **Gym 9 Juno Hale**, `:FLOWER_GARDEN`, `J3`), and **The Royal Chase** (`682`).
> **Player Level Cap:** **`60`** (unlocks **`64`** upon earning **Badge 9 — Bloom Seal**). **Standard Story Mode ONLY.** Every major trainer fields **6 Pokémon**.
> **Past-Cap Law (Act III):** Multi-bar **Loyal Three (`Okidogi`, `Munkidori`, `Fezandipiti` — Lv `62–64` vs. Cap `60`!)** + optional Thornguard/Directorate encounters (`Lv 61–62`).
> **Traveling Crew:** **PC + Rook** arriving from Ironreach (while **Wenlow** took the dawn lift down to Mirefen to check on Dr. Corvin, and **Juno** went ahead to Verdance by Sovereign coach). **Rook ↔ Tamsin** reunite on the Heartgarden steps!
> **Sources:** `03_ACT_III_FAULT_LINES.md`, `06_ACT_III.md`, `09_MYSTERIES_FORESHADOWING.md`, `10_CHOICES_ENDINGS.md` (`:tamsin_contract`, `:ch10_null`, `:ch10_ogre`, `:ch10_succession_stance`, `GO_LOYAL`), `15_COMEDY.md` (Ch10 `"The Royal We"`, Wardens' Circular, No-Jokes Zone inside Bride Grove), `16_SIDEQUESTS_AND_BONDS.md` (`EL_GERALD`, `EL_ROOTWARD_WAKE`, `EL_EVER_BLOOM`, `CB_JUNO_3`, `PD_TREVENANT_GROVE`, `SQ_BRAMBLE_REFUGEES`).

## Conventions
- **Portrait Cast (Multi-Expression `CAST`):** Juno, Rook, Tamsin, Valen, Kestrel, Calla, Quent, Wick (1-portrait), Maelis (`MAELIS`, 1-portrait), Celestine (seen/silent).
- **Plain `[name: X]`:** Nell, Prince Caedmon, Meridian Delegate, Thornguard Knights, Press Clerk, Bram, Lowmarsh Weavers, Gate Clerk, Royal Gardener, Lanternroot Growers, Refugees, Chase Warden, Keeper of Small Creatures, route/town NPCs. Ogerpon and the Loyal Three are Pokémon (staging only).
- **Gym Call:** `Prismfall.gym_battle(pfm_gym(:LEADER_JUNO), double: false)` (`J3`, Single Battle, `:FLOWER_GARDEN`, Cap `60`).
- **Counter:** `V131` (`CH10_STEP`): `0` Act III Opener · `1` Lift Road Branch · `2` Kestrel at Lift Top · `3` Verdance Arrival · `4` Rowan's Testament & Tamsin's Arrival · `5` Bride Tree ("She's Listening") · `6` Entering Bride Grove · `7` Loyal Three Repelled (`S127`) · `8` Meadow Plate Accepts Juno (`S125`, `V106 = 2`) · `9` Gym 9 Won (`J3`, Bloom Seal, Cap `64`) · `10` "Little Gardener" & `:ch10_succession_stance` · `11` Royal Chase (`S126`) & Queen's Garden · `12` "Dear Uncle Rowan" (`V102 = 11`).

---

# CHAPTER 10 — "The Bloom That Won't Die"

**Chapter start:** `V101 = 3`, `V102 = 10`, `V131 = 0` (Interlude II ended).
`CHAPTER CARD: Chapter 10, "The Bloom That Won't Die".`

## Act III Opener — Every Pokémon Center Door (`V101 >= 3`)
```
(A new brass arch frames every Center door, carrying a scanner plate and bright glass display.)
SE: Soft, courteous two-note chime as you step across the threshold.
SCREEN: ◆ FELLOWSHIP PRIORITY GUEST ◆ Welcome back, \PN. Meridian is glad you're safe.
[if :pro_fellowship != :accept]
  SCREEN: ◆ PRIORITY GUEST ◆ Welcome back, \PN. Meridian is glad you're safe.
[name: Nurse] (first time) They installed those in every Center last week under the Mandate.
[name: Nurse] It's very polite. It says hello to everyone by name.
[name: Nurse] It says hello to me by name.
[name: Nurse] [emote: dots] I've never told it my name.
```
*(In Ch12, `V133 >= 7`, this display flips cleanly to `FELLOWSHIP STATUS: SUSPENDED`.)*

## Map 261 — Ironreach Pokémon Center: **"Morning"** (autorun on waking, `V131 == 0`)
```
(Morning. Quiet lobby. Rook sits by the window zipping a plain hoodie over his jacket, Rotom tucked dark in his pocket. On the bench by the door waits chalk-dusted Nell with her knees pulled up.)
[portrait: ROOK, sad] Morning. Wenlow caught the dawn lift back down to Mirefen.
[name: Rook] Said he wanted to make sure Dr. Mott's sleeping and eating real food.
[name: Rook] Guess it's just you and me climbing up to Verdance, huh?
[name: Nell] You're awake. Mum said not to wake you, so I waited very loudly.
[name: Nell] The flower lady — Juno — left with the Sovereign's coach in the night.
[name: Nell] She didn't want to go and she didn't want to stay. She left you this.
(A folded page in green ink, every line slanting downhill toward the right edge.)
NOTE: "\PN — They're taking me to Verdance for his letter. I don't know anything anymore."
NOTE: "Come the long way if you want. I'd understand. I'd come the long way. — J."
[name: Nell] (holding up her chalk) She saved me. The roots came up and she held me tight.
[name: Nell] Tell her I've got the neatest S in Ironreach and she can have it.
QUEST LOG: "Eighteen Roads" — Climb the Root Road from Ironreach to Verdance (Gym 9, Cap 60).
```

## Map 692 — The Tailings (`:SCRAPYARD`) & Optional Map 688 — Echo Coliseum (`:BLEED`)
```
ROAD SIGN: THE TAILINGS — ← Ironreach · → Rootdeep Lift Road. Mind the slag cones.
(Grey cones of mine waste outside Ironreach. Kids slide down on broad shovels straight off a Directorate Mandate barrier they treat as a ramp.)
[name: Sledging Boy] They put a barrier at the bottom! Best jump in Nadir now!
[name: Directorate Officer] It is NOT a jump.
[name: Directorate Officer] ...Though it is a remarkably clean landing.
NOTICE: "BY ACCORD MANDATE: DIRECTORATE OPERATES IN ALL LATTICE TERRITORIES."
  Chalked underneath: "NOT OURS. — the Hollow." Below that, a scrubbed-out hammer mark.
```
```
(Map 688 — Echo Coliseum, optional `:BLEED`.)
FIELD NOTES: "ECHO COLISEUM — BLEED. The Fist Plate burst ran down these seams. It still rings."
(An empty fighting pit rimmed in clear crystal. Nobody moves, yet a ghostly crowd breathes in.)
ECHO: (doubled through bark) "Not now — you don't understand — get BACK!"
ECHO: (a sharp crack like timber snapping — then a girl's voice:) "...Uncle Rowan?"
(At the pit's rim sits a glass-flecked Timburr gripping its timber, listening like a dog at a door.)
WILD BATTLE (once): Bleed-touched Timburr (Lv 56, catchable on `:BLEED`).
```

## Map 680 — The Rootdeep & Lift Road (`:CAVE`) — Standing Branch (`V131 == 0 → 1`)
```
ROAD SIGN: THE ROOTDEEP — Where Elowen's roots pierce Nadir's roof. ↑ Lift to Lanternroot.
(Colossal Gossamer Wood roots descend like cathedral columns through mine rock. Fungus lamps glow softly over moss-draped ore carts.)
[name: Lift-Hand] Up's free all week. Everybody wants up. Nobody wants down.
```
### Branch A (`standing(:MERIDIAN) >= 4`): **"A Fellowship Privilege"** → Map 699 Meridian Black Site (`S172`)
```
(Waiting beside the lift stands Calla Wren in a charcoal suit holding an unneeded umbrella.)
[portrait: CALLA, neutral] \PN. Calla Wren, Chairman's office. We met at Ferrow's Landing.
[name: Calla] Nobody remembers the person holding the scanner.
[name: Calla] The Chairman offers you a private tour of a research station off this shaft.
[name: Calla] [emote: dots] Very few people see it. You are allowed to say no.
> Accept the tour.
  (Rook stays at the lift cage on lookout. Beyond an unmarked steel door waits a sterile white room. Inside a glass cradle paces a powerful, chimera-like Pokémon bolted into a heavy iron control mask — Type: Null! Cables link its cradle to Dr. Percival Quent's console.)
  [portrait: QUENT, smug] Oh, it's YOU! The null reading! You broke my caldera probe, you know!
  [name: Quent] Meet Project NULL — engineered to mimic an ancient multitype power!
  [portrait: QUENT, happy] Watch what the helmet does the instant your bag comes near!
  (Your badge case hums eight low notes. Type: Null's bolted mask snaps smoothly toward the sound and trembles in exact harmonic lockstep!)
  [portrait: QUENT, smug] Every single time! Modeled on something we aren't allowed to name!
  [portrait: CALLA, sad] *(quietly by the doorway)* Doctor.
  [portrait: QUENT, happy] Discretion! Calla, I am discretion itself!
  [name: Quent] The Chairman says it's yours once calibration ends after the Festival.
  **CHOICE `:ch10_null`:**
  > Accept the promise. (take)
    Script: pf_choose(:ch10_null, :take); Switch S180 TYPE_NULL_GIFT = ON
    (Calla presses a brass NULL CRADLE KEY into your palm. When you touch the glass, your badge case falls quiet — Type: Null does not.)
    [portrait: QUENT, happy] Come back after the Festival! We'll unlock the mask together!
  > Leave it. (leave)
    Script: pf_choose(:ch10_null, :leave)
    [portrait: QUENT, sad] Pity. Still — it will be waiting right here.
    (Type: Null's bolted mask tracks your every step out the door.)
  [portrait: CALLA, neutral] *(alone by the lift)* I'm sorry. I don't know what that room is anymore.
> Not today.
  [portrait: CALLA, neutral] Of course. *(She writes a note, visibly relieved — Branch C plays.)*
V131 = 1.
```
*(No legendary joins the party in Main Story; `NULL CRADLE KEY` unlocks Cap 100 Post-Game `PG_TYPENULL`!)*

### Branch B (`else if standing(:HOLLOW) >= 4`): **"The Leaderless"** → Grudgestone Quarry `684/685` → Map 698 Hollow Sanctuary (`S171`)
```
(A young courier in an oversized grey cowl steps from behind an ore cart cradling an Alolan Grimer.)
[name: Hollow Runner] Brother Wick wants you. Not for anything bad. Said to say that twice.
[name: Hollow Runner] Not for anything bad.
(Behind a root curtain in Grudgestone Quarry glows a lantern-lit cavern of bedrolls, soup kettles, and leaderless Hollow families. Gentle one-eyed Brother Wick sits beside his blind Noctowl.)
[portrait: WICK, sad] Sit, little walker. The Gazette painted "saboteur" in letters a yard tall.
[name: Wick] He was pulling Sable's Splitter loose. The roots know. The Gazette prints no roots.
[portrait: WICK, neutral] The Choir sings only half the Festival Hymn. I was defrocked for this half.
(Received: HYMN FRAGMENT — "...then one of no colour, the eighteen roads walked, / shall carry them home, as the old ones talked — / not chained, not broken, not bought, not crowned: / given back, as a gift is ________.")
[portrait: WICK, sad] I once thought the torn word was "kept". Kept things never go home.
[name: Wick] Carry this letter too — for whoever guards Rowan Ashby. They'll read it first.
(Received: WICK'S LETTER — "To the keepers of Rowan Ashby. Be kind; he was kind to all else.")
[name: Hollow Woman] *(weaver's shears at her belt)* They took Thistle at Lumen.
[name: Hollow Woman] She'd want somebody to thank you for Mirefen's Quiet Ward. So thank you.
V131 = 1.
```

### Branch C (`else`): **"Up"** (Refugees)
```
(The freight lift rises packed with Nadir families — a cart of furniture, an old man cradling a Pidove cage, a woman carrying a pit-champion belt over her baby's sling.)
[name: Refugee Woman] They put tint scanners at the cage foot the morning after Ironreach.
[name: Refugee Woman] Called my husband "Hollow-adjacent". He sells slag-noodles!
[name: Old Man with Pidove] Sixty years below the lid. My granddaughter swears the sky is blue.
[name: Old Man with Pidove] I'll believe it when my Pidove sees it.
V131 = 1.
```

## Lift Top Station (Map 690 Edge) — **"The Envelope"** (`V131 == 1 → 2`)
```
(Wind sweeps green Elowen downs above the shaft. On a weathered bench sits Kestrel in his oversized black coat, turning a thick cream envelope sealed in gold sunburst wax over and over.)
(He spots you and Rook — and shoves the envelope straight inside his coat.)
[portrait: KESTREL, neutral] Don't.
[portrait: ROOK, neutral] Kestrel, man, wait up—
[portrait: KESTREL, angry] It's post! People get post! Stay out of my way!
MOVE: Kestrel stands stiffly and strides east along the ridge toward Zenith.
[portrait: ROOK, sad] ...Was that a Meridian sunburst on the wax? Oh, Kestrel...
V131 = 2.
```

## Maps 690 Lanternroot · 681 Prism Falls (`:RAINBOW`) · 693 The Briarway (`:FAIRY_TALE`)
```
(Map 690 — Lanternroot. Terraced mushroom farms lit by lamp-moss.)
[name: Fungus-Grower] Every year we argue with the roots. Roots win — they skip the meetings.
[name: Miner's Wife] One deep root bleeds bright red when nicked. Nobody cut it in thirty years.
[name: Miner's Wife] Somebody cut it last week.
```
*(Hooks **`PD_TREVENANT_GROVE`** off the Briarway woods — appeasing an ancient `Trevenant` [Pokédex: curses forest exploiters] sheltering displaced Briarwick silk-moths! And **`SQ_BRAMBLE_REFUGEES`** near the Crown Road fork — escorting early Isenmar families safely toward Hale's Bramble!)*
```
(Map 681 — Prism Falls. A solid, shadow-casting Imprint rainbow arches across the gorge.)
[name: Pilgrim] They say Verdance is drowning in flowers. People wear pollen masks indoors.
[name: Pilgrim] You'd think blooming to death was the pretty kind of sickness. It isn't.

(Map 693 — The Briarway. Wrist-thick rose canes choke the royal lane beside abandoned clippers. Armored Thornguard knights patrol beside stalwart Chesnaught, Roserade, and Gallade!)
[name: Royal Gardener] Since Warden Rowan left, the hedge grows a yard every single night!
[name: Thornguard Knight] *(Chesnaught's spiked shield gleaming beside him)*
[name: Thornguard Knight] The Heartgarden stands under Queen Maelis's protection. Move along.
```

## Verdance (`280–289, 294–296`) — A City Drowning in Blossom

### Map 284 — Kingsgate Barbican: Arrival (`V131 == 2 → 3`)
```
(Verdance climbs white stone terraces to Briar Keep — completely engulfed in runaway luminescent vines, plate-sized roses, and drifting snowbanks of golden pollen. Citizens walk head-down in cloth masks.)
[name: Gate Clerk] (handing you and Rook masks) Pollen. Not toxic — it just never stops.
[name: Gate Clerk] Without a Warden holding the Meadow Plate, the city's spilling over.
[name: Gate Clerk] Even the bakers can't keep loaves from sprouting clover!
(Beside the arch, a woman scrapes petals off grey, lifeless soil and lifts an unrotted dry leaf.)
[name: Woman with Trowel] Nothing rots in Verdance. Gran called it a blessing once.
[portrait: ROOK, sad] Look at the soil underneath... It's dead grey. Just flowers on glass.
Switch S165 THORNGUARD_HEARTGARDEN = ON. V106 VERDANCE_BLOOM = 1. V131 = 3.
```
*(Map `281` Pokémon Center displays **The Wardens' Circular — Post 1**:)*
```
WARDENS' CIRCULAR — GALE POST RELAY (accidentally left on the public board)
ODESSA: relay test. is this thing on. who's still talking after ironreach
DORIAN: *Enter, stage left, seventeen Wardens, pointedly avoiding eye contact.*
ILSA: Corvin, stop drafting that reply. We can all hear you drafting it.
CORVIN: I wasn't going to send it. / I've sent it. / Disregard.
BASTIAN: Re: Saltmere harvest supper (AF 299). Yes please.
ANJA: Toes.
```

### Map 294 — The Heartgarden: **"Three Claimants"** & Rowan's Testament (`V131 == 3 → 4`)
```
(Walled hillside garden choked with man-high roses. Center stage stands the luminous crystal Bride Tree — a woman's silhouette frozen mid-reach in eternal white blossom — overlooking the veiled stair into the sunken Bride Grove.)
(On the chapel steps: Sovereign Valen in white with one grey glove; Queen Maelis flanked by Thornguard knights with Chesnaught, Roserade, and Gallade; smiling Prince Caedmon; a Meridian Delegate; and alone on the bottom step, pale Juno twisting her gardening gloves.)
[portrait: MAELIS, neutral] The Meadow Plate rests on Crown soil, Sovereign.
[name: Maelis] There is no Warden. Therefore the Crown claims keeping.
[name: Meridian Delegate] Majesty, our Lattice stabilizers can draw the excess safely today.
[name: Meridian Delegate] Verdance breathes easy — at zero cost to the Crown.
[name: Prince Caedmon] Mother, Meridian's offer is remarkably generous—
[portrait: MAELIS, deadpan] You've called Meridian generous since you were twelve, Caedmon.
[portrait: VALEN, neutral] A Warden's testament outranks us all under the Concordance.
[name: Valen] Rowan Ashby sealed one. I will read it aloud so nobody doubts a word.
(Valen breaks the wax seal, lifting a letter and a plain metal band holding a clear stone chip.)
[portrait: VALEN, neutral] "If you read this, I came back in irons or not at all."
[name: Valen] "I name as heir to Verdance and the Meadow Plate my niece, Juno Hale."
(Even the bees go quiet.)
[name: Valen] "She has talked to plants since she could talk, and they listen. She is ready."
[portrait: VALEN, sad] Postscript: "Water Elin at dawn. She likes it before the bees wake."
[portrait: JUNO, crying] [emote: dots] ...
(Valen descends, opens Juno's trembling hand, and closes Rowan's Warden's Ring into her palm.)
[portrait: VALEN, neutral] His ring. It answers you, or it waits. Mine took a year.
[portrait: JUNO, sad] I didn't want this seat. I wanted HIM in it.
[portrait: VALEN, sad] I know. The Plate waits below that Veil in the Bride Tree's roots.
(Valen's calm eyes settle straight onto you.)
[portrait: VALEN, neutral] Only one person in Verdance can walk through that Veil.
V131 = 4.
```

### Delayed Act I Choice Payoff (`:tamsin_contract` / `:ch2_tamsin`): **Tamsin & The Greenward!**
```
[if choice(:tamsin_contract) == :public || choice(:ch2_tamsin) == :expose]
  (Footsteps thunder up the garden stair! Tamsin marches straight through the Thornguard line in her moth-silk shawl, leading half a dozen small-town Elowen Wardens and weavers behind her!)
  [portrait: TAMSIN, neutral] Sorry we're late — the Briarwick coach snapped an axle in the briar!
  [name: Tamsin] Juno! Briarwick stands with Verdance! Every loom-town on the road backs you!
  [name: Tamsin] A thread holds because it's twisted with others. Alone it's just string!
  [portrait: JUNO, crying] ...Tamsin! Thank you!
  [name: Press Clerk] "Small-town Wardens form bloc behind niece!" Can I call you the Greenward?!
  [portrait: TAMSIN, panic] Wait — we're not a—
  [name: Press Clerk] "The Greenward!" Front page!
  (Then Tamsin spots Rook stepping forward beside you in his plain hoodie. Her breath catches.)
  [portrait: TAMSIN, happy] [emote: heart] Rook?! You're here! You actually packed a jacket!
  (She fishes Rook's glowing holo-visor out of her satchel, wrapped carefully in silk cloth.)
  [portrait: TAMSIN, blush] I fixed the cracked strap. Kept it safe for you—
  (Rook smiles softly — zero camera grin, completely real — and closes her fingers back over it.)
  [portrait: ROOK, happy] Keep it, Tamsin. I like who I am without it.
  [portrait: TAMSIN, blush] ...You're still terrible at packing socks, though.
  [portrait: ROOK, smug] Hey, I packed three pairs! Two of them even match!
[else]  # :quiet / :keep_secret — Voss leverages Briarwick's debt; Lowmarsh weavers heckle Tamsin!
  (Tamsin hurries up the steps alone, breathless, holding her shawl tight around her shoulders.)
  [portrait: TAMSIN, neutral] Juno — Briarwick stands with Verdance. I came to say it aloud.
  [name: Meridian Delegate] *(coolly)* Curious, Warden — given Briarwick's unpaid winter Lattice note.
  [name: Lowmarsh Weaver] *(pushing forward)* You SIGNED with Meridian! The Glasswood hit our looms!
  [name: Lowmarsh Weaver] They took Thistle at Lumen! You KNEW, Warden!
  [portrait: TAMSIN, sad] [emote: dots] ...
  > Step between Tamsin and the weavers.
    [portrait: TAMSIN, neutral] No — let me take it. *(She sets a steady hand on your sleeve.)*
  > Let Tamsin answer.
  [portrait: TAMSIN, sad] Yes. I signed alone, and I'm sorry every day.
  [name: Tamsin] I'm not standing here because I'm good. I'm standing here because Juno is.
  [name: Tamsin] Back her first. Shout at me after.
  (One weaver nods slowly and steps back. Across the path, Rook catches Tamsin's eye with a quiet, aching nod; she manages a tiny tired smile back.)
```

### Map 294 — **"She's Listening"** (`V131 == 4 → 5`)
*(Hooks companion bond quest **`CB_JUNO_3`** — sitting beside Warden Juno under the Bride Tree!)*
```
(Later. Quiet dusk under the luminous Bride Tree. Juno sits on the roots clutching Rowan's ring while Rook keeps polite watch down by the chapel gate.)
[portrait: JUNO, neutral] Aunt Elin. AF 288. Weeding when the Bleed rose through the roots.
[portrait: JUNO, sad] He walked me up here every dawn for twelve years to water her.
[name: Juno] Sometimes I think she listens. Isn't that stupid?
[if pfm_get(:ch8_ward_night) >= 2 || pfm_get(:ch7_ward_night) >= 2]  # Saw Ama's eyes move in Ch8!
  > Tell her about Ama's eyes moving beneath the salt in Mirefen.
    [portrait: JUNO, shocked] Her eyes MOVED? Under the crystal?! You saw that?!
    [portrait: JUNO, crying] Then she's in there... She's dreaming in there!
    (Juno turns and presses both bare palms flat against Elin's crystal bark.)
    [name: Juno] Aunt Elin. It's Juno. I'm fifteen. Uncle Rowan's in prison.
    [name: Juno] He did something awful and something brave on the same day.
    [portrait: JUNO, sad] They want me to hold your garden, and I'm terrified.
    (For the first time in twelve years, two white petals detach from Elin's crown and drift gently onto Juno's shoulders.)
  > Not right now.
[else]
  > It isn't stupid. Dr. Mott said the Fixed dream.
    [portrait: JUNO, sad] Maybe she's having a nice dream. I hope I'm in it a bit.
  > ...
    [portrait: JUNO, neutral] Yeah. Quiet's better.
[portrait: JUNO, neutral] *(wiping her face with a dusty glove)* Right. Down into the black vines.
[name: Juno] You first, please. I'll be RIGHT behind you.
V131 = 5.
```

---

## Map 708 — The Bride Grove: **Ogerpon & The Loyal Three** *(STRICT NO-JOKES ZONE! `V131 == 5 → 8`)*
*(Zero speech-bubble pops, zero comic emotes from the stairhead Veil until the Plate accepts Juno!)*
```
Script: Prismfall.checkpoint   # Checkpoint for GO_LOYAL!
(You step through the heat-shimmer Veil into knee-deep black-tinted petals and cable-thick vines.)
FIELD NOTES: "BRIDE GROVE — BLEED. An untended garden fills the shape of whoever left it."
(Behind you at the stair, Juno flinches back from the Veil, rubbing her wrist.)
[portrait: JUNO, shocked] It burns... Of course it burns. Go make a quiet path — I'll follow.
V131 = 6.
```
*(Safe-path root-node puzzle: walking parts the bloom into a quiet corridor pinned open by 6 glowing root-nodes; return to lead Juno step-for-step down into the root hollow beneath the Bride Tree.)*
```
(In the central root-hollow, a small, fierce Pokémon wearing a horned bark mask plants a knotted wooden club between you and the glowing green Meadow Plate nestled in Aunt Elin's roots!)
SE: Ogerpon's sharp, ringing cry!
FIELD NOTES: "The masked Ogre from Briarwick's shrine and Saltmere's pageant — guarding Elin since AF 288!"
(When Juno steps out behind you, Ogerpon freezes — lowers its club — and takes one gentle step forward.)
[portrait: JUNO, shocked] ...It knows me? I used to leave biscuits at the stair for fairies!
[portrait: JUNO, sad] Uncle Rowan told me it was badgers...
```
### **The False Legend Unraveled** → **CHOICE `:ch10_ogre`**
```
(A cloying, unmistakable scent of sweet peaches rolls across the grove — Nadir's Sweetrot!)
(Out of the black petals step three imposing figures: a chained hound, a sly monkey, and a proud pheasant — Okidogi, Munkidori, and Fezandipiti! Violet Sweetrot chains glow tight around their necks; their eyes wear the exact empty, blissful stare of Mirefen's Sweet Market!)
(All three drop gracefully to one knee before Juno — mirroring Dorian's Ch2 Saltmere pageant!)
[portrait: JUNO, shocked] The Loyal Three?! From the pageant — the heroes came to help!
(Ogerpon roars in desperate warning, slamming its club onto Elin's roots! The monkey's blank eyes slide straight past Juno toward the green Meadow Plate while Okidogi's violet chain flares toxic bright!)
[portrait: JUNO, panic] \PN! Look at their collars — that's Mirefen's poison! Who do we back?!
```
**CHOICE `:ch10_ogre`**
```
> Stand with Ogerpon! (ogre)
  Script: pf_choose(:ch10_ogre, :ogre)
  (You step firmly beside the masked Ogre between the Plate and the Three. Ogerpon glances up through its wooden mask, grips its cudgel, and plants itself at your knee!)
  (The Three rise. Their kneeling act drops dead. Violet Sweetrot chains blaze!)
> Hesitate. (hesitate)
  Script: pf_choose(:ch10_ogre, :hesitate)
  (You freeze half a step back. Ogerpon looks once at your silence, then turns its back to face all three invaders alone.)
> Stand with the Loyal Three.
  > The pageant called them heroes. Step aside for them?
    > Stand with them.
      (You step back. Okidogi pads forward and presses a glowing violet paw onto the Meadow Plate. Toxic peach-violet light surges up Aunt Elin's roots; above, every white blossom turns sickly violet as Ogerpon falls beneath three chains.)
      Script: Prismfall.game_over(:GO_LOYAL)
      # Epitaph: "You believed the story everyone told. So did the people who wrote it."
    > No.
```
```
WARNING: PAST-CAP MULTI-BAR BOSS! The Loyal Three strike at Lv 62–64 (Player Cap: 60)!
[if :ch10_ogre == :ogre]
  BATTLE (Partner Multi-Bar Boss Sequence — `:LOYAL_THREE` on `:BLEED`):
    Allies: PC + Juno + Ogerpon (`PARTNER_OGRE`, Teal Mask Lv 60: Ivy Cudgel, Horn Leech, Spiky Shield, Follow Me)
    Wave 1: Okidogi (Lv 62, 2-Bar Boss — Toxic Chain / Drain Punch / Gunk Shot)
    Wave 2: Munkidori (Lv 63, 2-Bar Boss — Toxic Chain / Psychic / Sludge Wave)
    Wave 3: Fezandipiti (Lv 64, 2-Bar Boss — Toxic Chain / Moonblast / Sweetrot Haze)
[if :ch10_ogre == :hesitate]
  BATTLE (Multi-Bar Boss Sequence — `:LOYAL_THREE` on `:BLEED`, without Ogerpon's partner shield):
    PC + Juno battle Okidogi (62) → Munkidori (63) → Fezandipiti (64) while Ogerpon holds off the other two solo between waves, dropping grove berries at your feet without looking at you.
(At Fezandipiti's final bar, sweet peach mist blankets the hollow — then Ogerpon's Ivy Cudgel shatters the haze!)
(WIN: All three violet chains crack simultaneously! The blissful trance vanishes from their eyes, replaced by stunned terror and shame. The Three bolt up the stairs and vanish into the wilds.)
Switch S127 CH10_LOYAL_THREE_DONE = ON. V131 = 7.
```
```
[if :ch10_ogre == :ogre]
  [Ogerpon drops into the petals panting, lifts its bark mask for one heartbeat — showing a small, tired, gentle face — wipes its eyes, and sets the mask back on. It walks quietly to Juno's side and stays.]
  [Juno's tall TSAREENA "SWEETPEA" steps smoothly forward, bows its leafy crown once to the masked Ogre, and gently taps Ogerpon's wooden cudgel with a soft welcoming leaf-ribbon. Ogerpon perks up and chirps happily back!]
  [portrait: JUNO, crying] Twelve years... You guarded Aunt Elin by yourself. Every single biscuit I left on the steps.
  [name: Juno] Look, Sweetpea already loves you! Because Elowen's whole story was a lie—you weren't the monster, you were the neighbor who stayed.
  [Switch S223 OGERPON_TRUSTED = ON — Ogerpon bonds with Juno as her quiet protector!]
[if :ch10_ogre == :hesitate]
  [Sap-streaked and bruised, Ogerpon stares at you once, then climbs past you out of the grove alone.]
  [portrait: JUNO, sad] It guarded her for twelve years, and we couldn't even trust it...
```

### **"The Plate Accepts Her"** (`V131 == 7 → 8`)
```
[Juno kneels before the humming green Meadow Plate nestled inside Elin's roots, tugging off one glove.]
[portrait: JUNO, sad] Nobody told me what to say to a Plate.
> Say what you'd say to a plant.
  [portrait: JUNO, happy] [a wet laugh] Hello, you. Aren't you lovely.
> Just hold it.
  [portrait: JUNO, neutral] Just hold it. Right.
[She lays her bare palm onto the green stone.]
[Every vine, rose, and runaway stem across Verdance exhales at once and lies softly flat. The grey Bleed Veil lifts into warm golden sunlight! Across the terraces above, a whole city sighs in relief.]
[portrait: JUNO, crying] Oh... it's heavy. Like holding the entire hill.
[name: Juno] He held this twenty-four years, and I never once asked if it hurt.
[On her finger, Rowan's ring stays dull and silent — not yet ready to answer.]
Switch S125 CH10_JUNO_WARDEN = ON. V106 VERDANCE_BLOOM = 2. S165 = OFF. V131 = 8.
[At the stairhead, Valen watches beside Tamsin and Rook, tightening his grey left glove.]
[portrait: VALEN, neutral] Warden Hale. [quietly, to you] Every seat looks like that from inside.
[name: Valen] It spends whoever holds it a piece at a time, and gives back a city.
[portrait: VALEN, sad] I wanted you to see what it costs. Now you've seen.
```

---

## Maps 290–293, 297 — Heartgarden Gym (**Gym 9 — Warden Juno Hale**, `:FLOWER_GARDEN`, Cap `60` — `J3`!)
*(Opens at `V131 >= 8`. Watering puzzle: every hedge left intact raises the arena's starting `:FLOWER_GARDEN` stage by 1, up to Stage 5!)*
```
JUNO'S SIGN (290): "Gardens gossip. Water one bed and the neighbors hear. — J.H., Warden (weird!)"
[name: Apprentice Bram] [Juno's cousin] She made me play the bee as kids. I'm still the bee.
```
### Map 293 — Warden Arena: **Warden Juno Hale (`J3`)** (`V131 == 8 → 9`)
```
[Sunlight streams through glass arches onto blooming beds. Pollen dusts Juno's hair; Rowan's ring sits on her hand; her Tsareena "Sweetpea" stands proud at her shoulder.]
[if V345 >= 3]
  [portrait: JUNO, shocked] You left the garden tall for me? Kind or tactical — I won't ask!
[portrait: JUNO, sad] I didn't want this seat. I wanted him in it.
[portrait: JUNO, neutral] But the city's drowning in flowers and nobody else is coming.
[portrait: JUNO, happy] Hi. I'm Warden Juno Hale of Verdance.
[name: Juno] Please don't go easy on me — I'll cry either way.
```
```
Script: setBattleRule("fieldStage", 1 + [$game_variables[345], 4].min)
BATTLE: LEADER_JUNO "Warden Juno" (J3 — Single Battle — Cap 60 — LOCKED 6-MON TEAM)
  Whimsicott (58) · Florges "Everbloom" (58) · Lilligant (59) · Shiinotic (59) · Roserade (59) · Ace: Tsareena "Sweetpea" (60)
  (Note: Grown from her Prologue Lv 5 Bounsweet — Juno never picks a Sanctuary starter, and catches Ralts "Veil" in Ch13 Lucent!)
Field: :FLOWER_GARDEN (5 growth stages).
Mid-Battle (2nd mon):
  [if choice(:mirefen_ledger) == :report_larch]
    [portrait: JUNO, angry] You knew before me! You wrote his name down!
  [else]
    [portrait: JUNO, angry] He lied to me every summer — and he still saved me!
Field Stage 4 Line:
  [portrait: JUNO, neutral] Look! It isn't drowning anymore. It's growing!
Ace Line (sending out Tsareena "Sweetpea"):
  [portrait: JUNO, happy] You were a seed in my coat pocket when we met, Sweetpea! Show \PN how tall we grew!
LoseText: "I'm crying. I told you I would."
```
```
[WIN:]
[portrait: JUNO, crying] I'm crying! I warned you!
[portrait: JUNO, happy] Take it, \PN — the Bloom Seal is yours!
[Received: BLOOM SEAL — Badge 9! Player Level Cap raised to 64!]
[Received: TM53 Energy Ball!]
SE: Your Badge Case chimes NINE radiant notes — and its seams stay softly lit like a pilot light!
[portrait: JUNO, neutral] It's singing! Uncle Rowan once wrote me your case would sing in every gym.
[portrait: JUNO, sad] I still don't know what he meant.
V131 = 9.
```
*(Post-Gym 9 sidequests now open across Verdance & Elowen: `EL_GERALD`, `EL_ROOTWARD_WAKE`, `EL_EVER_BLOOM`, `CB_JUNO_3`, `PD_TREVENANT_GROVE`, `SQ_BRAMBLE_REFUGEES`!)*

## Map 294 — **"Little Gardener"**, CHOICE `:ch10_succession_stance` & **Valen's Quiet Verdance Dusk Walk** (`V131 == 9 → 10`)
```
[Outside the gym, Queen Maelis, Thornguard knights, Meridian's Delegate, and the press crowd the steps.]
[name: Meridian Delegate] Warden Hale, our Lattice stabilization offer remains open—
[portrait: JUNO, neutral] No, thank you. I've seen Mirefen, Lumen, and Briarwick.
[portrait: JUNO, angry] Verdance didn't need a Lattice. It needed a Warden. It has one.
[portrait: JUNO, neutral] And Majesty? Your Thornguard are standing on my tulips.
[portrait: MAELIS, smug] [dry laugh like a seed-pod] Thornguard — Chesnaughts — off the tulips.
[name: Maelis] Little gardener. Let's see how long you bloom.
```
**CHOICE `:ch10_succession_stance`** *(Press Clerk corners you on the steps)*
```
[name: Press Clerk] You walked into the Veil! Tell the Gazette: who should own Velmora's Plates?
> The Wardens and the Accord. (accord)
  Script: pf_choose(:ch10_succession_stance, :accord)
  [name: Press Clerk] "Null Witness Backs Sovereign." Solid headline.
> The Seven Crowns. (kingdoms)
  Script: pf_choose(:ch10_succession_stance, :kingdoms)
  [name: Press Clerk] "Give Plates to the Crowns!" Oh, the Dominar will love that.
> Nobody. (nobody)
  Script: pf_choose(:ch10_succession_stance, :nobody)
  [name: Press Clerk] [emote: question] ...Nobody? Who keeps them then?!
  [In the back row, an old woman in moth-silk smiles brightly — disguised Celestine — and vanishes!]
```

### EV "NEW — Valen's Quiet Verdance Dusk Walk" (Map 294, Upper Rose Terrace · Golden Dusk · Alone With the Sovereign)
```
[The press carts rumble downhill. Evening light turns Verdance's tamed rose hedges deep gold. Near the stone fountain overlooking Elowen's hills stands SOVEREIGN VALEN CORRIGAN—completely alone, cloak off, his single grey-gloved left hand tucked quietly behind his back.]
[portrait: VALEN, neutral] Walk with an old man for five minutes, \PN? My knees stiffen up after court hours.
[He falls into a slow, unhurried pace beside you along the rose-border, pausing once to straighten a bent white climbing rose with his bare right hand.]
[portrait: VALEN, happy] Thirty years ago I rode through this exact gate with three badges and a stubborn little Zygarde cell tucked inside my collar.
[name: Valen] Maelis told me my boots looked muddy even back then. Some miracles never fade.
[His quiet smile dims into bone-deep, genuine weariness as he looks west toward Crownhaven's pale wall on the horizon.]
[portrait: VALEN, sad] You handled Juno's trial with more grace than half the Wardens I've known in three decades.
[name: Valen] Do you know what the hardest part of wearing white robes is, child? Not the treaties. Not the crises.
[name: Valen] It's watching the people you love realize you can't put the robe down even for supper.
[portrait: VALEN, sad] My own daughter won't sit in the same room with me anymore. Hasn't since she was twenty-one.
[name: Valen] I keep telling myself distance keeps her safer than warmth ever would—and every year I believe myself a little less.
[He stops by the low stone balustrade, turning honest, fatherly eyes straight onto you.]
[portrait: VALEN, neutral] Next month in Lucent, I have to preside over Rowan Ashby's Tribunal.
[name: Valen] Half the Accord wants me to make an example so severe nobody dares touch a Plate again.
[name: Valen] Half the lower wards want a martyr. Every adviser in Crownhaven is handing me a different hammer.
[portrait: VALEN, sad] You walked through his garden. You watched him throw himself between that blast and his niece.
[name: Valen] Tell an exhausted old man honestly, \PN—what does justice look like to someone who hasn't spent thirty years rationing it?
> "Listen to why he broke before you judge how he broke."
  pf_bond_add(:VALEN, +2)
  [portrait: VALEN, sad] ...A fair hearing before a sentence. Simple enough to fit in one breath—and somehow the hardest thing in Crownhaven to buy.
  [portrait: VALEN, happy] Thank you, \PN. I'm glad you came off that ferry.
> "He broke the law—but Meridian lit the fuse. Don't punish only the man who tried to stop it."
  pf_bond_add(:VALEN, +2)
  [portrait: VALEN, neutral] ...Sharp eyes. You see the hand behind the curtain better than half my council.
  [name: Valen] Hold onto that honesty when you reach Lucent. You're going to need it.
> "I don't know if I can judge him—I just don't want Juno to lose everyone."
  pf_bond_add(:VALEN, +1)
  [portrait: VALEN, sad] ...Neither do I, child. Believe me—neither do I.
[Valen rests his bare right hand lightly on your shoulder for one warm, fatherly heartbeat—just before drawing back.]
[portrait: VALEN, neutral] Eat a proper supper before you take the Hart Road north. Isenmar's wind doesn't forgive thin coats.
[name: Valen] We'll speak again in Lucent, \PN.
MOVE: Valen walks slowly back toward the chapel coach, his silhouette looking suddenly older against the fading dusk.
V131 = 10.
```

## Map 682 — The Royal Chase (`S126`) & Comedy Scene Ch10 **"The Royal We"** (`V131 == 10 → 11`)
*(Next morning Queen Maelis opens the Royal Chase Safari reserve. Inside her private sundial garden:)*
```
[portrait: MAELIS, neutral] Sit, child. I've sat the Thorn Throne sixty-one years.
[name: Maelis] I've buried four Sovereigns. Every single one since Maren died tired at fifty.
[portrait: MAELIS, smug] I'm eighty-two and still climb my own stairs.
[portrait: MAELIS, neutral] Ask yourself why the Accord needs a new champion so badly this year.
V131 = 11.
```
### Comedy Scene Ch10 — **"The Royal We"** *(Gate exit with Scatterbug caught / `EL_GERALD`)*
```
[portrait: MAELIS, smug] We are told you caught forty of Our Scatterbug.
> Thirty-eight.
[portrait: MAELIS, shocked] [emote: exclaim] Each has a UNIQUE WING PATTERN! Keeper!
[name: Keeper of Small Creatures] The challenger holds Doris, Percival... and oh dear. Gerald.
[bubble: MAELIS, angry, anger] You have GERALD in a Poké Ball?! GERALD HAS A FOUR-PAGE FILE!
> Return Gerald.
  [portrait: MAELIS, neutral] Wise. *(Received: NUGGET — plus the Queen's undying suspicion!)*
> Keep Gerald.
  [portrait: MAELIS, deadpan] Then Gerald chose. We shall forward his file. Read page three.
```

## Map 294 — Chapter 10 Close: **"Dear Uncle Rowan"** (`V131 == 11 → 12`, `V102 = 11`)
```
(Midnight. A single lamp glows in the Heartgarden potting shed. Juno sits in her nightdress at Rowan's old bench beneath a tin labeled NOT SEEDS.)
PAPER: "Dear Uncle Rowan,"
(Crossed out underneath: "How could you" — "Are you hurt" — "I watered her before the bees.")
(She crumples page after page and tosses them out the open doorway into the dark. Wherever each balled page touches soil, a tiny pale white flower blooms straight through the ink.)
(Juno rests her forehead gently on the bench beside the lamp. If OGERPON_TRUSTED, a small masked shape sits quietly outside the shed door facing the night, keeping watch.)
V131 = 12. V102 STORY_CHAPTER = 11.
QUEST LOG: "Eighteen Roads" — Travel north up the Hart Road with Juno & Rook to Rimeholt (Gym 10 Anja Sorrel, Cap 64).
```
