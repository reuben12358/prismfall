# Script: Post-Game (Cap 100) — "Fallmorn: The Sovereign's Registry & Endgame Suite"

> **SUPERSEDED (2026-12-26).** This is the story before the December reboot: do not build, cite or review from it. The built story is `story/50` to `70_REBOOT_SCRIPT_*.md`; the story that ships is v8 (`CANON.md` section 3). See `CANON.md` at the repository root.

> **Final playable script** for the **Cap `100` Post-Game** (**2026-12-10 Story Buff-Up**).
> **Unlock Condition:** Completing Chapter 21 (`40_SCRIPT_CH21.md`) on any ending except *The Gilded Chain* sets `S160 POSTGAME = ON` and **raises Player Level Cap to `100`**!
> **Scope by Ending:** **Full** (*Golden Dawn*, *Homecoming*, *Homecoming Unfinished*, *Empty Lighthouse*, *Long Vigil*, *Borrowed Crown*) · **Partial** (*Hollow Spring* & *Concord Dawn*: Spire + Tier 1 only) · **None** (*The Gilded Chain*).
> **100% Pokémon-World Soul:** Dedicated Pokédex-myth capture quests for all 7 Kingdom Legendaries (`Ogerpon, Pecharunt, Kyogre, Groudon, Zekrom, Reshiram, Giratina`), **100% Zygarde**, adopting **Type: Null (`Project NULL`)** through your Starter's gentle head-press, Corvin's Ebbmouth Beach Sunday, Dex & Yamper's Fizzbolt Stand beside Rook & Tamsin's Studio, plus **23 Post-Game Quests** (`16_SIDEQUESTS_AND_BONDS.md`)!
> **Sources:** `08_ACT_V.md`, `05_ACT_V_SOVEREIGN_AND_POSTGAME.md`, `10_CHOICES_ENDINGS.md` §6, `16_SIDEQUESTS_AND_BONDS.md` (`PG_*` + `CR_LIN`), `design/CAMEOS.md` *(active cameos: `Shelly, Garret, Amaria & Titania, Shiv, Lin` + original `Zara`; `Nova` appears on the live Ruin Route!)*.

## Conventions
- **Zero Narration Boxes:** All action, movement, environment shifts, and Pokémon cries live strictly in `[bracketed stage directions]`, never printed as prose narration boxes.
- **Capture Rule:** Every post-game legendary is a `Prismfall::Bosses` encounter (`2–3` Bars, `:catch => :last_bar` — shatter the shields before Poké Balls lock on!). Gift legends (**Type: Null**, **Kubfu**, **Zygarde Cube**) follow dedicated trials.
- **Counter `V143` (`PG_STEP`):** `0` Morning After · `1` Sovereign's Registry Open (`S270`) · `2` Companion Closures (`PG_TYPENULL`, Ebbmouth Sunday, Studio & Dex, Lighthouse, Voss's Sunrise) · `3` Valen's Memorial & Zygarde · `4` Spire & 18-Warden Lv 100 Gauntlet (`S266/S267`) · `5` Distortion Core (`S268`) · `6` Concord Zero (`S269`).
- **Quest Flags:** `S270 PG_LEGENDS_BOARD_OPEN` · `S271–S278` Tier 1 clears · `S279 PG_TIER2_RIFTS_OPEN` · `S280–S284` Tier 2 clears · `S285 PG_TIER3_APEX_OPEN` · `S286–S293` Tier 3 clears · `S294 PG_ARCEUS_CONVERGENCE_DONE`.

---

## P0. The Morning After (`S262 → V143 = 0`)
```
[if S263 PG_HOMECOMING_WORLD]
  [Morning above Pilgrim's Rest. Outside the open casement stretches an ordinary, cloudless blue sky — zero ripples, zero violet Bleed tint at the window glass. Along Ferrow's distant coast, quarantine buoys lie neatly stacked ashore.]
  [Your foreign Starter stretches in a rectangle of plain morning sunlight beside a steaming tin cup and a crisp note in Larch's jagged ink: "The Sovereign's Registry is open in the Spire lobby. Eat real toast before you climb the stairs. — I.L."]
[if S264 PG_VIGIL_WORLD]
  [Morning. Crownhaven's sky shimmers faintly and quietly; all eighteen Plates sleep beneath the mended Crown.]
  [if :ch21_final == :keep] [You glance down at your bare left hand resting on the wool quilt. Plain warm skin — for now.]
  [A tin cup sits atop Larch's note: "Registry. Spire lobby. Come once you've slept. — I.L."]
V143 = 0.
```

---

## P1. Professor Larch's Sovereign's Registry (`Concordance Spire Lobby`, `V143 == 0 → 1`, `S270`)
```
[The newly finished Concordance Spire lobby gleams in warm morning light — zero Meridian neon, plain white stone and carved cedar benches. An oak easel holds eighteen neat columns of pinned Warden dispatches. Professor Imelda Larch stands beside it holding a steaming mug of kelp tea, reading glasses crooked on her nose.]
[portrait: LARCH, happy] Champion! Look sharp — you've barely been crowned twenty-four hours and every single Warden in Velmora already sent dispatches!
[name: Larch] Seems half the continent's old legends woke when the sky cleared, stretched their wings, and decided they weren't quite ready to go back to sleep.
[portrait: LARCH, neutral] Hear me clearly, \PN: none of them are chained anymore. None of them belong to a crown, a guild, or a Lattice.
[name: Larch] Some want to weigh the kid who carried heaven home. Some are lonely and looking for a partner who won't put a collar on them.
[portrait: LARCH, angry] One or two cards are pinned in red ink. Respect the red ink, please — I didn't drag you through five Acts just to lose you to a grumpy mythical in a cavern!
[portrait: LARCH, smug] Oh, and I named it the Sovereign's Registry. Dorian lobbied hard for "The Grand Tour." I threatened to brew kelp tea backstage at his opera hall, and I won.
Switch S270 PG_LEGENDS_BOARD_OPEN = ON. V143 = 1.
```

### Tier 1 — Regional Encores, Companion Closures & Mythicals (`Lv 88–95`, `S271–S278`)
- **`PG_MELOETTA` (`S271`) — Dorian's Grand Encore (`Crownhaven Opera Hall`):**
  ```
  [Crownhaven's newly un-censored Opera Hall, velvet curtains parted to full sunlight. Dorian Pell sweeps a low, genuine bow beside Meloetta, who hums a sparkling arpeggio.]
  [portrait: DORIAN, happy] Champion! Front row, center aisle — I kept the velvet seat warm!
  [name: Dorian] She held back half her octave in Act One so you could earn your footing, darling. Tonight is her true Opening Night!
  [Battle Dorian's Lv 100 troupe, then Meloetta — 2 Bars, :GRAND_STAGE, :catch => :last_bar!]
  [portrait: DORIAN, sad] ...Take her on tour across Hallow Strait, darling. My playhouse was always too small for a voice like hers — and the whole world is an un-quarantined stage now.
  ```
- **`PG_OGERPON` (`S272`) — The Masks of Gloamwood (`Verdance Bride Tree`):**
  ```
  [Beneath golden autumn leaves drifting off the Bride Tree stands Juno Hale in a thick knit sweater, Aunt Elin waving cheerfully from the porch behind her while Ogerpon adjusts all four masks on a mossy stump.]
  [portrait: JUNO, happy] Look at the leaves, \PN! Real orange ones! I've been stepping on crunchy ones all morning like a five-year-old!
  [portrait: JUNO, neutral] The Loyal Three crept back to Verdance's border stones at sunrise — three centuries ashamed of what Pecharunt's chains made them do. Time someone told them they're free too.
  [Battle the freed Loyal Three, then Ogerpon across all four masks — :catch => :last_bar! Ogerpon hops straight into your Poké Ball beaming behind its teal mask!]
  [portrait: JUNO, happy] Take care of her out there! And bring her back for October cider!
  ```
- **`PG_PECHARUNT` (`S273`) — The Bitter Mochi Seal (`Lightless Deep`):**
  ```
  [Deep inside the dark crystal fissure, Corvin (if CORVIN_FREED, holding pf_wenlow_tin) or Mother Gutter pours one steaming spoonful of Professor Larch's kelp tea straight onto the sealed peach shell!]
  [if CORVIN_FREED]
    [portrait: CORVIN, smug] Fascinating. Three centuries of neurotoxic peach-sap defeated instantly by Imelda Larch's terrible herbal infusion. Remind me to publish a footnote.
  [else]
    [portrait: GUTTER, happy] Ha! Bitterness beats sweet poison every single time, ferry-kid! Grab your Poké Balls!
  [Battle & catch Pecharunt — :catch => :last_bar!]
  ```
- **`PG_REGIS` (`S274`) — The Stonesleep Braille:**
  ```
  [Duneholt's Fossil Dig Lab. Sahar Ostrand wipes chalk off her spectacles, beaming over three fresh braille rubbings.]
  [portrait: SAHAR, happy] Champion! The Bleed tint cleared off Stonesleep's seal-doors this morning — and guess what?
  [name: Sahar] All those dots weren't a warning curse after all! It's an invitation to wake the titans across Ossaria, Isenmar, and Zenith — and Regigigas is still snoring down inside Aurelia's vault!
  [portrait: SAHAR, smug] Grab your boots. I'm finally publishing a paper that doesn't get confiscated by Crownhaven!
  ```
- **`PG_LAKES` (`S275`) — The Three Mirror Lakes:**
  ```
  [Lucent's calm northern shore. Ilsa stands barefoot on the gravel beside Archseer Dask, zero earmuffs, smiling at three silver ripples.]
  [portrait: ILSA, neutral] Without the Mind Plate shouting over the water, I can finally hear the three lakes breathing on their own — Lucent, Rime, and Sallow.
  [portrait: DASK, happy] Uxie, Mesprit, and Azelf have waited three centuries for quiet mirrors, Champion. Go meet them.
  ```
- **`PG_KAITO_DOJO_SCROLLS` / `PG_KUBFU` (`S277`) — Kaito's Dojo Scrolls (`Proving Ring / Ironreach`):**
  ```
  [Kaito Ren grins broad beneath open coastal sunlight, snapping his black training wraps tight beside Lucario and Sawk.]
  [portrait: KAITO, happy] Five rounds, zero bag items, full veteran squad! You're Champion of Velmora now, kid — you can finally afford to lose a spar!
  [portrait: KAITO, neutral] Beat my line and I'll introduce you to a stubborn little Kubfu who refuses to listen to anyone shorter than Lucario.
  [Unlocks Kubfu, both Scroll Towers, AND repeatable Lv 100 Kaito Full Veteran Rematches: Machamp 100, Conkeldurr 100, Hawlucha 100, Mienshao 100, Sawk 100, Mega Lucario 100!]
  ```
- **`PG_ROAMERS` (`S278`) — Velmora Roamers & Mythicals:** Every Warden pins one regional rumor (Legendary Birds, Beasts, Lati@s, Heatran, Cresselia & Darkrai, Swords of Justice, Forces of Nature).

---

## P2. Signature Companion Closures (`V143 >= 1 → 2`)

### **1. `PG_TYPENULL` (`S276`) — "Type: Null Unmasked" (`Cogsworth Black Site`)**
*(Opened via `NULL CRADLE KEY` or Calla if `CALLA_ALIVE`, joined by Redeemed Kestrel if `!KESTREL_LOST` — direct emotional payoff to Ch17's Sun Court & Ch21's Bar-3 hesitation!)*
```
[Deep beneath Cogsworth Foundry sits Dr. Quent's abandoned Project NULL calibration bay — glass vats dark, monitors dead save for one flickering amber containment ring. Inside the open glass cage crouches an earlier synthetic prototype wearing a heavy, bolted iron control helmet: TYPE: NULL. Every time a stray spark pops overhead, it flinches back against the cold steel wall, growling hoarsely through the iron visor.]
[if !KESTREL_LOST]
  [Redeemed Kestrel stops three paces from the open cage door, staring silently down at the iron bolts clamped tight across the creature's brow. His bare left wrist — faint latch-marks still pale where Voss's Gauntlet once bit — twitches once.]
  [portrait: KESTREL, sad] ...Look at those clamps, \PN. Exact same brass latch pattern Quent used on my Gauntlet.
  [name: Kestrel] Voss strapped his control rig around my wrist. They bolted it clean round this thing's whole head and left it in the dark when Silvally graduated.
  [portrait: KESTREL, neutral] Stand back a second — let me shut down these last two guard-drones first so nothing spooks it.
[else]
  [if CALLA_ALIVE]
    [portrait: CALLA, sad] That's Prototype Zero-Two. Quent wrote "excess emotional variance — seal helmet" on its chart and walked out. I'm so sorry I filed that sheet, \PN.
  [else]
    [portrait: LARCH, sad] Poor creature... bolted inside an iron mask because Aurelian wanted an instrument that wouldn't flinch.

[After shutting down Quent's residual security drones, you lower your Poké Balls completely and step slowly across the quiet floor empty-handed. Type: Null backs hard into the corner, claws scraping steel, letting out a ragged warning snarl.]
[if !KESTREL_LOST]
  [portrait: KESTREL, sad] Easy... easy, buddy. Nobody's putting another hand on your latches unless you want them gone. Look — bare hands. Same as you.
[Without waiting for a command, YOUR foreign NULL Starter steps quietly out from beside your boots and paces straight into the dim containment ring!]
[Type: Null freezes mid-snarl, peering through the narrow iron eye-slit. Slowly, gently, your foreign Starter lifts its chin and presses its warm forehead squarely against Type: Null's cold iron helmet — breathing slow, calm, unafraid — while you and Kestrel kneel beside it with empty hands.]
[SFX: Low, trembling hum answering straight back from beneath the mask! Just like Silvally in Aurelia's Sun Court and on Crownhaven's floor, the caged outsider recognizes the free outsider!]
[CRACK — PING — SNAP! One by one, Type: Null shakes its head fiercely against your Starter's gentle pressure until the rusted control-bolts shear clean apart! The heavy iron helmet splits open and clatters harmlessly onto the steel floor!]
[Type: Null blinks wide, clear silver eyes in the dim light, sniffs your Starter's cheek once with a soft, bright chime, and nudges its newly freed crest happily straight into your bare palm!]
[if !KESTREL_LOST]
  [portrait: KESTREL, happy] ...Heh. Look at that — didn't even need a crowbar. Just needed somebody to stop treating it like a machine.
  [portrait: KESTREL, smug] Take care of it, \PN. And don't forget Quent's seventeen Memory Discs sitting on that shelf — better in your Bag than rotting down here.
RECEIVE: TYPE: NULL (Joins your party!) + ALL 17 MEMORY DISCS (unlocks Genesect side-chamber!).
Switch S276 PG_TYPENULL_DONE = ON.
```

### **2. "Sunday at the Beach" (`Ebbmouth Shoreline` — Corvin & Wenlow's Promise)**
```
[if CORVIN_FREED]
  [Bright, plain afternoon sunshine along Ebbmouth's sandy cove — the River Ebb running cleanly out to sea in one honest direction. Seated awkwardly on a sun-bleached driftwood log with his dark apothecary coat draped across a rock, plague half-mask folded neatly in his lap, and black trouser cuffs rolled past his pale shins sits Dr. Corvin Mott.]
  [Beside his left boot, his Toxapex floats happily in a shallow tide-pool; curled peacefully against his right knee, patting warm sand with one stubby paw, sits Wenlow's Chansey.]
  [Resting atop the driftwood between them sits Wenlow's dented bandage tin (pf_wenlow_tin) — its lid propped slightly open to reveal Rook's crisp Ch8 Mirefen Rotom Polaroid tucked safely beneath clean gauze: four grinning kids and a Chansey holding chopsticks over 4/10 marsh noodles.]
  [portrait: CORVIN, neutral] Ah. The Champion of Velmora arrives unannounced during my unauthorized absence from clinical duty.
  [portrait: CORVIN, smug] Before you ask: yes, my ankles are aggressively sunburned; yes, ocean salinity is scientifically hostile to linen trousers; and no, I am not prescribing anything until Monday morning.
  [Chansey chirps happily, nudging the open bandage tin toward you so the Polaroid catches the sea-light. Corvin's wry smile softens into something deeply, quietly human.]
  [portrait: CORVIN, sad] ...He wrote "Ebbmouth Beach — Sunday, zero patients!" in the back margin of every single Mirefen ward chart for eight months.
  [name: Corvin] Swore up and down that if he ever dragged me onto real sand, I'd probably try to hand the ocean an itemized bill for salt-water irritation.
  [Corvin picks up the faded Polaroid carefully by its white border, looking at Wenlow's crooked grin for one warm, still heartbeat before tucking it cleanly back inside the dry tin.]
  [portrait: CORVIN, happy] For the record, \PN — I haven't billed the tide a single Pokédollar. And I think the boy would have clapped.
  [portrait: CORVIN, neutral] Sit down for ten minutes, Champion. Chansey brought extra fresh MooMoo Milk, and Doctor's orders say even heroes get one afternoon off.
  RECEIVE: MAX REVIVE ×3 & SACRED ASH (Wenlow's Clinic Keepsake).
```

### **3. Dex & Yamper's Fizzbolt Stand Beside Rook & Tamsin's Studio (`Briarwick / Lumen Border Road`)**
```
[Sunlit stone courtyard halfway between Briarwick's moth-groves and Lumen's newly calm skyline. On the right gleams a warm timber workshop signed LOOM & SOUND STUDIO — ZERO SPONSORS; right next door under a crooked bright-yellow awning stands a bustling soda cart painted in giant wobbly letters: DEX'S OFFICIAL CHAMPION-APPROVED FIZZBOLT STAND!]
[Twelve-year-old Dex waves two frosty bottles over his head at double speed while his ecstatic Yamper darts back and forth between customers carrying paper napkins in its mouth!]
[name: Dex] FRESH BERRY-BOLT! CITRUS-SPARK! SPECIAL ONE-YEAR-ANNIVERSARY "I WOKE UP FROM BEING GLASS" DOUBLE-FIZZ — HALF OFF IF YOU PET YAMPER FIRST!
[name: Dex] WAIT — NO WAY! \PN!! HEY ROOK! HEY TAMSIN! THE ACTUAL CHAMPION JUST WALKED UP TO MY CART!
[The workshop door flies open. Rook Calder trots out wearing a plain sawdust-dusted tee with Tamsin's moth-silk ribbon pinned neatly over his pocket, Rotom zooming lazily behind his ear with its lens politely capped; Tamsin follows right behind carrying a bolt of pale gold silk while Galvantula waves two legs from her shoulder.]
[portrait: ROOK, happy] Whoa, whoa, easy, Dex — lower the fizz pressure! Last time Yamper knocked a cap off near my studio doorway I spent three hours mopping sticky berry-foam off my acoustic mixing board!
[name: Dex] That was ONE time, Rook! And Yamper apologized! Didn't you, buddy?!
[Yamper barks proudly and bounces straight onto your shoes, wagging its whole back half!]
[portrait: TAMSIN, happy] Ignore both of them, \PN — come look inside! All six Briarwick looms running by sunlight and hand-treadle, Rook's sound-room packed solid with Saltmere musicians all week, and not a single Meridian contract within fifty miles!
[portrait: ROOK, smug] Zero algorithm, zero glowing ads, pure real sound — and honestly? Dex brings in twice the foot traffic my old Spire channel ever did.
[name: Dex] Hear that?! I'm basically the co-manager! Here, Champion — one house special on the cart! First time I can hand you a bottle without freezing halfway through the sales pitch!
[portrait: TAMSIN, happy] Stay for tea when you've finished your Registry rounds, \PN. Your plain wool travel coat is almost hemmed!
RECEIVE: FIZZBOLT SPECIAL ×5 (Full Heal + PP restore keepsake).
```

### **4. Ferrow's Landing Lighthouse — Hesper Vane, Morwen's Grave & Kestrel's Ghost Seat**
```
[Top of Ferrow's Landing Lighthouse. Salt breeze blows cleanly through open panes. Hesper Vane polishes the great brass Fresnel lens without turning around.]
[portrait: HESPER, neutral] Sprog. Captain Edda swore up and down you'd climb these steep stairs before autumn was out.
[portrait: HESPER, sad] Sit down on the oil-crate and tell me about Morwen's last night in Crownhaven. You were five — tell me every scrap you remember anyway.
[if S141 CH15_ECHO_DONE]
  [You tell her quietly — Ines at the door with her Choir tuning-fork, the blue Chandelure echo in Gravenmoor, Mismagius covering five-year-old eyes, and Morwen whispering "I'll carry the name."]
  [Hesper's rag stops dead on the brass. Her thin shoulders go utterly still.]
  [portrait: HESPER, sad] [emote: dots] ...Ten years I spat on my own daughter's headstone. Right in front of her boy.
  [She sets the polishing cloth neatly across the sill and picks up a packed canvas carpet-bag already waiting by the hatch.]
  [portrait: HESPER, neutral] Good thing the ferries sail straight to Antumbra's coast again. I'm taking the morning boat to Gravenmoor.
  [name: Hesper] A seventy-eight-year-old woman owes her daughter an apology — and a fresh bouquet of sea-thrift.
[if !KESTREL_LOST]
  [portrait: HESPER, smug] Oh — and Kestrel writes every single Tuesday now. Atrocious handwriting — looks like an angry Staraptor stepped in ink.
  [name: Hesper] Ysolde formally offered him Gravenmoor's Ghost Warden seat last week, and half the letter is him complaining about the cathedral damp!
  [portrait: HESPER, happy] I framed his worst page right beside my lamp-glass.
  [if S971 == ON]
    [SECRET DAWN SPAR EPILOGUE: Footsteps echo up the spiral stairs! Redeemed Kestrel leans through the lamp-room hatch holding two fresh flatbread rolls, Aegislash hovering lazily behind his shoulder, grinning at the sole Life Orb tucked in your Bag.]
    [portrait: KESTREL, smug] Thought I'd find you up here letting Gran brag about my handwriting, \PN.
    [portrait: KESTREL, happy] Sun's barely over Tidewatch cliff — zero Gauntlets, zero timelines, zero gods watching. Meet me down on the exact flat rock from Day One for a plain dawn spar?
    [Optional repeatable Level 100 Dawn Spar vs. Redeemed Kestrel (Absol, Scizor, Salamence, Alakazam, Mawile, Ace Aegislash / Mega Gallade — Lv 100)!]
  [if S141 CH15_ECHO_DONE]
    [Optional Revisit — Gravenmoor Cathedral Courtyard: Hesper Vane kneels stiffly on dry moss beside Morwen's cleaned stone, laying fresh coastal sea-thrift beside Ysolde's warm lantern while Kestrel stands quietly two paces back holding his grandmother's shawl.]
    [portrait: HESPER, sad] I'm sorry, Morwen. Ten years too late, and my knees won't let me kneel straight — still, I came.
    [portrait: YSOLDE, happy] She hears you, Hesper. And look at the boy you raised — she'd be terribly proud of both of you.
    [portrait: KESTREL, sad] ...Come on, Gran. Ferry leaves at four — and yes, I'll carry your bag.
[else]
  [portrait: HESPER, sad] I still trim and light the top lamp for the boy every dusk. Nobody out on the strait needs it anymore. I light it anyway.
V143 = 2.
```

### **5. `PG_VOSS_SUNRISE` (If `PC_SPARED_VOSS` — Basilica Detention Terrace at Dawn)**
```
[Early morning on Crownhaven Basilica's eastern parapet. Under quiet, respectful Wardguard watch sits Aurelian Voss in a timber wheeled chair, wrapped in a plain grey wool blanket, scarred hands resting folded in his lap. Standing calmly beside his shoulder holding two chipped mugs stands Professor Imelda Larch.]
[portrait: VOSS, sad] Good morning, \PN. You stepped in front of divine Judgment for the man who tried to wire you into a machine.
[name: Voss] Objectively speaking, a terrible return on investment.
[portrait: LARCH, neutral] Shut your mouth for thirty seconds and look east, Aurelian.
[Pure gold daylight climbs cleanly above the cloud-sea — zero Lattice pylons humming on the ridge, zero neon haze, zero violet Bleed anywhere along the horizon.]
[Voss watches the bright line spread across ordinary clouds for a long, quiet minute. Something ancient and iron-tight finally loosens behind his eyes.]
[portrait: VOSS, neutral] ...Twenty-five years, Imelda. Twenty-five years drawing equations to prop up the sky because I was sure it would fall the second nobody held it.
[portrait: VOSS, happy] It really doesn't need an engine after all, does it?
[portrait: LARCH, sad] Never did, you stubborn fool. Now drink your kelp tea before it goes cold.
[portrait: VOSS, happy] ...Still tastes like boiled harbor rope. Good to know some constants survived the Prismfall.
```

---

## P3. Valen's Memorial: **`Zygarde` Chooses (`PG_ZYGARDE`, `V143 >= 1 → 3`)**
```
[Crownhaven's quiet Basilica Garden beneath newly planted saplings. Brann Holloway forged Sovereign Valen's memorial straight from the empty Crown's silver-iron ring — plain dark metal set flush into unpolished granite, zero grand statue, exactly as Valen asked. Resting gently atop the iron ring pulses a single emerald Zygarde Cell.]
[if ILSA_RECONCILED]
  [Provost Ilsa Marr sits calmly on the stone border with her thick earmuffs looped loose around her neck, Sigrun Ashfall resting a warm forearm beside hers.]
  [portrait: SIGRUN, neutral] Plain iron. No speeches carved on it. Old man actually got his wish for once.
  [portrait: BRANN, sad] Swore I'd throw away my hammer if anybody tried to bolt gold trim onto it. Fits him right.
[if ZYGARDE_CHOOSES]   # Valen Bond >= 3 OR ILSA_RECONCILED
  [The luminous green Cell lifts cleanly off the dark iron, circles your foreign Starter once, and settles warm straight into your open palm!]
  [if ILSA_RECONCILED]
    [portrait: ILSA, neutral] On his very last night, Father asked that little green spark if choosing order over justice had been wrong.
    [portrait: ILSA, happy] It never answered him while he wore the Crown. Watching it choose you — I think that's its answer.
  RECEIVE: ZYGARDE CUBE (completes the Velmora Cell hunt; unlocks 100% Zygarde in Tier 3!).
[else]
  [The single emerald Cell glows steadily atop the dark iron ring, waiting patiently in the sun.]
V143 = 3.
```

---

## P4. Tier 2 Hairline Rifts, Tier 3 Kingdom Legends & Endgame Facilities (`S266–S294`, `V143 >= 1 → 4`)

### Tier 2 — Hairline Rifts & Shardfall Isles (`Lv 95–98`, `S279`, `S280–S284`)
*Unlocks after 4 Tier-1 clears + `S268`.* With Velmora's quarantine lifted, **Captain Edda's ferry** now sails straight to the outer **Shardfall Isles (`905`)**!
```
[Ferrow's Landing Pier. Captain Edda waves you straight up the newly painted gangplank of the Dovetail.]
[portrait: EDDA, happy] First passenger voyage past Hallow Strait in three hundred years, sprog — Shardfall Isles straight ahead!
[name: Edda] Pack extra Ultra Balls. Sailors swear the island guardians don't like lazy tourists.

[PG_UBS — Gravenmoor Overlook:]
[portrait: YSOLDE, neutral] Eleven hairline Bleed rifts remain open while Giratina's wound knits shut, \PN.
[name: Ysolde] Strange guests slip through until the Glass closes. Quiet them gently and send them home — or keep their company if they choose you.

[PG_RUIN_QUARTET — Aurelia Cliffs:]
[portrait: SAHAR, neutral] King Aurelius buried four cursed stakes across four kingdoms before AF 0 — treasure turned to envy, dread, blight, and ruin!
[portrait: CELESTINE, smug] Pull every stake clean, little walker. Bad heirlooms shouldn't be left rotting in the garden.

[PG_CALYREX — Hoarwood Shrine:]
[portrait: ANJA, neutral] Old winter king woke up north of Rimeholt, Champion — riding a steed made of frost and harvest-song.
[portrait: YSOLDE, happy] Show it the plain winter returning to Isenmar. It will know you by your stride.
```
- **`PG_TAPUS`:** Guardians of the Shardfall Isles (`905`).
- **`PG_PARADOX`:** Prism Echoes deep inside Shardfall's crater.

### Tier 3 — The 7 Kingdom Legendaries & The 18-Plate Convergence (`Lv 98–100`, `S285`, `S286–S294`)
Every story legendary fought earlier (`:catch => false`) returns for a dedicated **Pokédex-myth Cap-100 catch hunt (`:catch => :last_bar`)**:
```
[1. Kyogre — Isenmar Ice Vault:]
[portrait: ANJA, happy] No war horns today, Champion! Just one clean call over open blue water — show the old whale it doesn't have to drown anybody to be remembered!

[2. Groudon — Duneholt Undersands:]
[portrait: SAHAR, happy] The drills are scrapped for good, \PN! Bone-carters cleared the lower sand-basin — Groudon wants one fair spar on solid ground!

[3. Zekrom — Cogsworth Storm Spire:]
[portrait: ROOK, smug] Zero chains, zero Meridian siphons — just plain storm clouds over Cogsworth! Zekrom's been circling the tower waiting for the kid who broke its cage!

[4. Reshiram — Wyrmscar Rift (unlocks Kyurem):]
[portrait: SIGRUN, neutral] White fire bowed to my shoulder on the Glass Dunes, \PN — and it hasn't stopped staring north waiting for you.
[name: Sigrun] Beat me in one quick warmup over the brazier, prove your truth hasn't rusted since Day Seven, and Reshiram's waiting inside the canyon!

[5. Giratina Origin (Antumbra Distortion Core 910 — P5 below) & Zygarde 100% Complete (Valen's Memorial — P3 above)!]
[Together with Tier 1's Ogerpon & Pecharunt, all 7 Kingdom Legendaries are catchable!]

[6. PG_ARCEUS — The 18-Plate Convergence (S294):]
[All eighteen Wardens kneel empty-handed around the sunlit Concordance Ring to witness Arceus (Lv 100, 4 Bars, Legend Plate, :catch => :last_bar)!]
[Your foreign Starter steps smoothly beside your knee as eighteen golden trails descend softly out of open blue clouds.]
[name: Arceus] Little light. And small uncolored friend. You walked back up the mountain.
[name: Arceus] I spoke truly when I said I would not take what is not given. Will you grant me an honest test beneath a plain sky?
[On capture — Arceus inclines its radiant wheel smoothly into your waiting Poké Ball:]
[name: Arceus] Then I will walk beside you a while, walker. Not chained. Not bought. Given.
```

### Endgame Battle Facilities: **The Concordance Spire & `PG_18_WARDEN_GAUNTLET`** (`S266`, `S267`)
- **The Concordance Spire (`S266`):** Crownhaven's premier **Lv 100 Battle Tower** (Singles, Doubles, Multi-Partner with any Close-Bond companion!).
- **`PG_18_WARDEN_GAUNTLET` (`S267`) — The 18-Warden Lv 100 Gauntlet:**
  - Challenge all **18 Wardens back-to-back at Level 100** in **EXACT Reboot Gym 1–18 Order**:
    `1. Kaito Ren (Lv 100 Mega Lucario & Sawk)` → `2. Dorian Pell (Lv 100 Meloetta)` → `3. Tamsin` → `4. Marisol` → `5. Rook` → `6. Sahar` → `7. Corvin` → `8. Brann` → `9. Juno` → `10. Anja` → `11. Odessa` → `12. Ilsa` → `13. Bastian` → `14. Ysolde` → `15. Magnus` → `16. Nyx` → `17. Celestine` → `18. Sigrun (Lv 100 Mega Salamence)`!
  - In *Homecoming* / *Golden Dawn*, all 18 battles run **fieldless** (*"No fields, no Plates — just us and what we taught our partners."*). Any Warden who refused in *Homecoming, Unfinished* leaves an empty pedestal displaying their `11_FINALE_LINES.md` §3 epilogue slide.
  ```
  [portrait: KAITO, happy] First on the bill again, kid! Zero seals to Champion — show every Warden here what you're made of!
  [portrait: DORIAN, happy] Second act, full house, Meloetta in prime voice and zero censorship! Places, darling!
  [portrait: JUNO, happy] Ninth in line — and this time I didn't forget my speech! Ready, Sweetpea?!
  [portrait: SIGRUN, neutral] All eighteen of us in clean order. No Plates tilting the floor. Just trainers and partners. Come on!
  V143 = 4.
  ```
- **Eevee Octave Rematch:** Vesper Lindqvist & the 8 Choir singers host repeatable Lv 100 Z-Move exhibition runs in the Memorial Garden (`489`).

---

## P5. Antumbra Distortion Core (`910`, `S268`, `V143 >= 4 → 5`)
```
[Archseer Imre Dask waits calmly beside Vigil's Grave Glass, heterochromatic eyes fixed on the hairline violet fracture humming in midair.]
[portrait: DASK, neutral] The tear in Giratina's side never fully knitted after Gravenmoor, Champion.
[name: Archseer Dask] Walk straight in, quiet the guardian of the reverse, and don't look back over your shoulder — habit by now, isn't it?
```
- Traverse the inverted labyrinth (`910`) to rematch and capture **Giratina Origin** (`Lv 98`, Griseous Core, `:catch => :last_bar`).
- On capture or victory, the Glass seam quiets — sealing runaway Bleed rifts across Velmora (`S268 = ON`).

---

## P6. Concord Zero — Dr. Quent's Post-Game Teaser Arc (`S269`, `V143 == 5 → 6`)
*(Opens after clearing the 18-Warden Gauntlet `S267`, or immediately on Concord Dawn!)*
```
[Pinned completely alone at the bottom corner of Larch's wooden Registry board hangs a stark black calling card bearing Dr. Percival Quent's tiny, cheerful fountain-pen script: "Your Legend resonance waveforms were the loveliest curve I ever measured. Naturally, I kept a backup copy. — P.Q."]
[portrait: LARCH, angry] ...He kept the calibration logs. That giggling little menace kept a backup!
[name: Larch] Calla — pull every dormant Spire sub-basement invoice! We are not leaving a single mirror-coil plugged in beneath Lumen!
Switch S269 PG_CONCORD_ZERO = ON. V143 = 6.

[1. The Readings — Sealed Lumen Spire Sub-Basement:]
[if CALLA_ALIVE]
  [portrait: CALLA, neutral] Found it, \PN. Ghost power draw routing straight off an old maintenance breaker — marked "Storage Annex Zero."
[else]
  [portrait: LARCH, neutral] Followed the copper line three floors beneath Spire's ruins. Steel door's still humming.

[2. Zero — Inside Annex Zero:]
[A dim glass chamber lit by a stolen Arbiter Engine coil cradling a shimmering, silent, colorless silhouette modeled directly on UNIMPRINTED-01! Dr. Percival Quent spins joyfully in an office chair holding a glowing clipboard.]
[portrait: QUENT, happy] Ah! Subject Unimprinted-01! Right on schedule — and look, you brought the original resonance signature straight to my doorstep!
[name: Quent] Aurelian got so sentimental about suns and empires. Me? I simply wanted to know what happens when you press "replay" on an anomaly!
[portrait: LARCH, angry] Shut that coil down, Percival! Have you learned NOTHING from twenty people nearly dying in Crownhaven?!
[portrait: QUENT, smug] I learned to keep off-site backups, Professor! Now hold still — let's measure you against your own echo!

[3. Retention — Battle: Typeless Resonance Echo + Dr. Quent's Lv 100 Team!]
[WIN: The stolen coil pops and fades to grey dust. Quent clutches his clipboard against his chest, backing fast toward the stairwell.]
[portrait: QUENT, panic] Indefinite! Look at subsection four — I clearly wrote "indefinite research retention" on the waiver form!
[if MARCHETTI_TURNED]
  [Commander Helene Marchetti steps cleanly out of the stairwell shadow beside her uncollared Houndoom, holding steel Accord cuffs.]
  [portrait: MARCHETTI, neutral] Form's expired, Doctor. Hands behind your back — the Accord court has questions about Mirefen too.
[else]
  [Quent triggers a smoke capsule and slips laughing down a maintenance hatch into the dark.]
  [portrait: LARCH, sad] ...We broke his machine, \PN. Keep an eye on the margins anyway.
```

---

## P7. Optional Sister-Game Forefathers Cameos (`design/CAMEOS.md`, Active Roster!)
Accessible purely through Giratina's hairline Glass rifts (**never** in the main story or Festival; ONLY these five active cameos + original Riot Punk Zara appear on the Main Route):
1. **`CR_LIN` — "the meteor champion" (`FESTIVAL_LIN`, Reborn — Lv 100 Post-Game Superboss!):**
   - Hesper spots *"a green-haired woman who speaks without capital letters"* at Ferrow's Lighthouse Lamp Room (`106`) at night; she challenges you inside the **Distortion Core antechamber (`910`)**!
   ```
   [if END_HOMECOMING || END_GOLDEN_DAWN]
     [portrait: LIN, neutral] you gave it back. good. i couldn't.
   [elif END_LONG_VIGIL]
     [portrait: LIN, neutral] you kept it. i kept mine too. look at us.
   [else]
     [portrait: LIN, neutral] it's quiet, isn't it. for a while.
   [portrait: LIN, smug] alright, little blank page. show me what beat an eighteen-plate god.
   ```
   - **Battle:** `Prismfall.cameo_battle(:FESTIVAL_LIN, "Lin", 1)` — **Lv 100 Superboss**, Ace: **Togekiss (`Oblivion Wing`)**! Rewards the **Ledger Lens** Key Item and a lowercase lighthouse note: `"see you in the next one."` (`S188 = ON`).
2. **Shelly (`FESTIVAL_SHELLY` v2, Reborn — Gossamer Deepwood `525`, Lv 100 Doubles):**
   ```
   [name: Shelly] Hi again! My Yanmega and Volcarona learned a whole new rhythm from Briarwick's silk-moths — want to see?
   ```
3. **Garret (`FESTIVAL_GARRET` v2, Desolation — Ironreach Lower Shafts `263`, Lv 100):**
   ```
   [name: Garret] Heard Marrowgate's gate finally opened cleanly. Good. Reminds me of another place called Eden — let's spar for the folks who made it home.
   ```
4. **Amaria & Titania (`FESTIVAL_AMARIA` + `FESTIVAL_TITANIA` v2, Reborn — Drowned Aurelia `824–826`, Lv 100 Doubles):**
   ```
   [name: Amaria] The water down here feels warm now — Deliverer wanted to swim with you one last time!
   [name: Titania] Less talking, more battling. Let's see if Champion status blunted your edge.
   ```
5. **Shiv (`FESTIVAL_SHIV` v2, Desolation — Gloaming Dusk-Chapels `440`, Lv 100):**
   ```
   [portrait: SHIV, happy] Real stars over Gloaming now! My Ambipom hates waking up early, so let's make this loud!
   ```
6. **Riot Punk Zara (`PUNK_ZARA`, Original Nadir Muralist — Moon Market `423`, Lv 100 Repeatable):**
   ```
   [name: Zara] Painted the whole independent wall fresh with Stencil and Voltage! Think you can keep up with Underveil's loudest?
   ```
*(Note: Desolation's **Nova** (`FESTIVAL_NOVA` v1) appears exclusively on the live **Ruin Route**!)*
