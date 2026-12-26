# Script: Chapter 17 — "The Drowned Crown" (Underveil After the Raid, Gym 16 Nyx Calloway, Drowned Aurelia Sun Court, Legend Plate Named, Voss & Project NULL Silvally · END OF ACT IV)

> **SUPERSEDED (2026-12-26).** This is the story before the December reboot: do not build, cite or review from it. The built story is `story/50` to `70_REBOOT_SCRIPT_*.md`; the story that ships is v8 (`CANON.md` section 3). See `CANON.md` at the repository root.

> **Levels and caps** in this script are from when it was written (the 12-07 reboot); the game's are in `design/LEVEL_CURVE.md` and `pbs/trainers.txt`.

> **Final playable script** for Chapter 17, closing **Act IV — The Drowned Crown** (2026-12-10 Story Buff-Up).
> **Scope:** **Midstair** (`830`), **The Brink** (`832`, `:STORMFRONT`), **The Hanging Stair** (`820`, `:SCRAPYARD`), **The Drownings** (`821`, `:WATER_SURFACE`) & **Under the Drownings** (`822`, Dive), **Underveil** (`420–425` Lantern Tiers, Moon Market, Sump Docks, Barons' Stair), **Gym 16 — Nyx Calloway** (`430–434` Hall of Whispers, `:NEW_MOON` Double Battle), **Accord Archive Branch** (`838`), **Drowned Aurelia** (`824` Drowned Spires, `825` Air Halls, `826` Sun Court), and optional **Ironbloom** (`828`, `:BLEED`).
> **Player Level Cap:** **`86`** (beating Gym 16 Nyx Calloway awards the **Umbra Seal** and unlocks **Act V Cap `88`**!).
> **Past-Cap Law (Act IV — Standard baseline; scales in Hard/Casual):** Every major trainer fields **6 Pokémon**. Key story battles exceed your player cap (`86`): **Terrace Warden Gilder-Automaton (`Lv 86–87`)**, **Sun Court Rear-Guard Admin Kroll or Quent (`Lv 88–89` vs. Cap `86`!, Full 6-Mon)**, and optional cameo **Amaria & Titania (`Lv 88`)**!
> **100% Pokémon-World Soul (CRITICAL):** Strictly Pokémon, Moves, Synchro-Collars, and Plate/Lattice tech throughout! On the Barons' Stair (`425`), rebuilt **`GO_INTO_THE_LINE`** features Meridian's iron **`Bastiodon`** shield-wall backed by **collar-overclocked `Magnezone` & `Inteleon`** locking `Flash Cannon` / `Snipe Shot` onto the gap — triggering an involuntary collar-reflex beam if you force the crowd forward (*"They didn't choose. The collar did."*).
> **Sources:** `07_ACT_IV.md`, `03_CAST.md`, `09_MYSTERIES_FORESHADOWING.md`, `10_CHOICES_ENDINGS.md` (`:ch17_nyx`, `:ch17_voss_offer`, `GO_INTO_THE_LINE`, `GO_THE_THRONE`), `15_COMEDY.md` (Ch17 `"The Price"` + Strict No-Jokes Zones at Barricades & Sun Court), `16_SIDEQUESTS_AND_BONDS.md` (`NA_MOON_MARKET_DOGS`, `NA_GUTTER_DEBTS`, `AS_FORGE_REMEMBERS`, `AS_OLD_CINDER`, `AS_BRAZIER_WRIT`, `OS_TYRANT_HEART`, `SQ_AMARIA_TITANIA`, `SQ_ZARA_UNDERVEIL`, `CB_ODESSA_NYX_2`).

## Conventions
- **Zero Narration Boxes:** All action, movement, camera cuts, and Pokémon cries live strictly in `[bracketed stage directions]`, never printed as prose narration boxes.
- **Portrait Cast (Multi-Expression `CAST`):** Nyx, Odessa, Sahar, Edda, Rook, Voss, Kroll (or Quent), Ysolde, Brann, Rowan (if `ROWAN_ALIVE`), plus 1-portrait side cast: Mother Gutter (`GUTTER`), and PC (`\pf[PLAYER,...]` at Midstair grief beat & the Legend Plate cradle).
- **Plain `[name: X]`:** Nyx's Courier, Barricade Protestors, Shield-Captain, Sump Barons, Salvage Crew, Amaria & Titania (optional cameo), Zara (optional cameo), route/gym trainers.
- **Gym 16 Call:** `Prismfall.gym_battle(pfm_gym(:LEADER_NYX), double: true)` on `:NEW_MOON` (Full 6-Mon Shadow-Broker Double Battle, Cap `86`).
- **Sun Court Admin Call:** `TrainerBattle.start(:MERIDIAN_KROLL, "Sabine", 1)` — or `TrainerBattle.start(:MERIDIAN_QUENT, "Percival", 2)` if `KROLL_EXPOSED_CH13` — Past-Cap `Lv 88–89`, Full 6-Mon on `:CAVE`.
- **Counter `V138` (`CH17_STEP`):** `0` Drowned Road · `1` Underveil Barricades (`GO_INTO_THE_LINE`) · `2` Nyx in Moon Market · `3` Nadir Independence (`S149`) · `4` Gym 16 Won (`Umbra Seal`, Cap `88`) · `5` Nyx's Bargain & Confession · `6` Accord Archive Branch (if eligible) · `7` Dive into Aurelia · `8` Sun Court: Legend Plate Named (`S148`) · `9` Voss & Project NULL (`Silvally`, `:ch17_voss_offer`) · `10` Admin Battle & Cradle Taken (`S147`) · `11` Ysolde's 41 Lanterns · `12` Brann's Dawn Confession · `13` Docks Close: END OF ACT IV (`V101 = 5`, `V102 = 18`).
- **State Set Here:** `S147 CH17_AURELIA_DONE`, `S148 CH17_SHARD_NAMED`, `S149 CH17_NADIR_INDEPENDENT`, `V111 NADIR_STATE = 3`. Keys: `:ch17_nyx`, `:ch17_voss_offer`. Game Overs: `GO_INTO_THE_LINE`, `GO_THE_THRONE`. Key Items: `ARENA SCHEMATICS` (`:trade`), `MAREN'S HYMN PAGE` (Archive).
- **Strict No-Jokes Zones:** At Underveil's Barricades (`V138 0 → 1`) through Nadir Independence (`V138 3`), and from Drowned Aurelia's Sun Court (`V138 7 → 8`) all the way through Brann's confession and Act IV's close!

---

# CHAPTER 17 — "The Drowned Crown"

**Chapter start:** `V102 = 17`, `V138 = 0`.
`CHAPTER CARD: Chapter 17, "The Drowned Crown".`
**Quest Log ("Eighteen Roads"):** *Descend into Underveil. Nadir is burning. Gym 16 awaits.*
*(Note: Returning trainers with 15+ Seals can also clear **`AS_FORGE_REMEMBERS`**, **`AS_OLD_CINDER`**, **`AS_BRAZIER_WRIT`** in Ashkaar and **`OS_TYRANT_HEART`** in Ossaria!)*

---

## Maps 830, 832, 820, 821, 822 — The Drowned Road & Grief After Wenlow
```
[Map 830 — Midstair. Cold ash drifts up the stalled freight-lift shaft from Nadir. Torn lift-union banners snap in the draft. Rook stands with one hand jammed over the cage's return button; his Rotom hovers low behind his elbow with its camera lens clicked completely shut.]
[portrait: ROOK, sad] I keep thinking about those terrible marsh noodles in Mirefen.
[name: Rook] Four out of ten, tops. Saltier than Ebbmouth's bay. And Wenlow still ate two bowls just so Dr. Mott wouldn't notice he'd burned the garlic.
[portrait: ROOK, angry] He wasn't even a fighter, \PN. He carried extra adhesive tape for kids who scraped their knees on the stilt-walks!
[name: Rook] And Meridian's topside ticker ran a fifteen-second banner calling it "ambient infrastructure clearance." Didn't even print his name.
[Rotom drifts silently down to tap your wrist; in your jacket pocket, your foreign Starter's Poké Ball pops open on its own. Your Starter steps onto the iron grating, stares down into the rising smoke, and lets out one low, trembling cry — remembering Wenlow's bandage-scented hands.]
\pf[PLAYER,sad] He didn't drop the trays this time.
[Rook freezes, his hand slipping half an inch off the brass lever. His fast cadence breaks into something quiet and raw.]
[portrait: ROOK, sad] ...Yeah. Kid never could walk three feet without spilling MooMoo Milk, and he held a whole doorway steady when it mattered.
[name: Rook] Look — I'm heading back topside. If I held the tape, I'm putting the fake grin back on for Voss's cameras by nine so I keep Spire floor clearance.
[portrait: ROOK, neutral] And if I already leaked it? Fine. I'll hijack a rooftop relay with Rotom till my thumbs blister.
[name: Rook] Either way, somebody up in the neon has to remember what this smoke smelled like.
\pf[PLAYER,neutral] Don't go in there alone, Rook. Tell Tamsin where you are.
[portrait: ROOK, happy] Look at you, sounding like Professor Larch already. Deal. One message every night — zero sponsors, zero filter.
[He gives your shoulder one tight squeeze, knuckles white on the iron gate, and rides the creaking cage back up into Zenith's glare. Your Starter nudges your palm once before stepping back beside your boots.]
```
## Map 821 — The Drownings: **Finishing the Round** *(Voice-Polished — story weak-spot fix #1, design/STORY_WEAK_SPOTS.md)* *(STRICT NO-JOKES ZONE)*
```
[if TEO_SAVED]
  [Map 821 — The Drownings. Stranded fishing skiffs tilt sideways in the drained mud. On an upturned hull sits TEO, a pale frost of old glass still edging his knuckles, an Ebbmouth bandage tin open beside him — the exact dented tin Wenlow carried. A Wingull with a torn primary waits steady on his knee.]
  [portrait: TEO, sad] Don't say it. I know. Mari called me before the lift crews even stopped shouting.
  [He winds linen gauze around the Wingull's wing, slow and stubbornly neat, the way Wenlow taught him on Ebbmouth's quay.]
  [name: Teo] He hauled that steel beam off my leg at Ironreach. Him and you. Shaking so hard he dropped his tin twice in the dust.
  [name: Teo] Then he walked back to the Quiet Ward and stood in a doorway for a girl whose name he didn't even know.
  [The Wingull spreads its wrapped wing once. Teo keeps one careful thumb on its shoulder a second longer.]
  > "He'd want you to finish the round."
    \pf[PLAYER, sad] He'd want you to finish the round.
    [Teo lets out one short, rough breath that almost becomes a laugh and stops halfway.]
    [portrait: TEO, neutral] He'd tell me I tied the knot too tight. ...Yeah. I'm checking every hull on this bank. Every boat he'd have stopped at.
  > "Come down to Underveil with me."
    \pf[PLAYER, neutral] Come down to Underveil with me.
    [portrait: TEO, neutral] Not yet. Somebody has to do the boring part while you fight the big fights. That was always his job. Guess it's mine now.
  [He lifts the Wingull into the grey harbor draft. It beats twice, unsteady, and catches the wind.]
  [portrait: TEO, sad] Tell Dr. Mott the Ebbmouth docks still owe him an apprentice. Tell him I'm learning.
[else]
  [Map 821 — The Drownings. MARISOL stands knee-deep in black tidal silt beside a canted Ebb Guild skiff, sleeves rolled to the elbows, her brass union whistle hanging silent against her collar.]
  [portrait: MARISOL, sad] Wenlow came back to Ebbmouth every rest-day. Sat by Teo's glass on the quay and talked to it like my brother could answer.
  [name: Marisol] Told him about Corvin's clinic. The noodle pot. You.
  [She watches the thin column of Nadir smoke climb past the cliff rim and does not wipe her cheek.]
  [portrait: MARISOL, neutral] Nobody's left to sit with my brother on rest-days now. So I'll take the bench.
  [name: Marisol] Go on. Underveil needs you, and I've got hulls to right before the tide remembers where it belongs.
```

- **The Brink (`832`, `:STORMFRONT`):** Cliff lip overlooking drained mud-flats where the Sump once stood, exposing drowned Aurelian spires below Underveil; **Glassfall Sliver #1**; 2 trainers (`Lv 81`: Bird Keeper Wren, Ace Trainer Ottoline).
- **The Hanging Stair (`820`, `:SCRAPYARD`):** Chain-ladders bolted down the cliff as Nadir refugees climb upward past you; **Glassfall Sliver #2** atop scrap-tower; 3 trainers (`Lv 81–82`: Lift-Hand Cobb, Punk Ruin, Hollow Medic Iver).
- **The Drownings (`821`, `:WATER_SURFACE`) & Under the Drownings (`822`, Dive):** Stranded fishing boats, drying kelp, Coastwatch cliff door to `838` Accord Archive; **Glassfall Sliver #4** on seabed; 5 trainers (`Lv 82–83`).
  - `[name: Mudlark] Fault pulled the Sump's plug overnight. Ledgers, salt-barrels, old gold nails, a soggy upright piano — keeping the piano. Nobody's taxing a drowned piano.`

---

## Maps 420 & 425 — Underveil Barricades & Rebuilt **`GO_INTO_THE_LINE`** *(STRICT NO-JOKES ZONE! `V138 == 0 → 1`)*
```
[Underveil — lantern-lit towers crowning drowned Aurelia beneath the Dread Plate's eternal night. Today the stairs choke with grey smoke. Shattered lanterns crunch underfoot; forty-one sheeted figures line the Tier wall, small chalked names written neatly on slate beside each cot.]
[Across the first landing spreads a towering, glistening wall of violet sludge — a colossal MUK puffing acrid steam toward the advancing Directorate boots. Perched atop an upturned fruit-crate with an iron-bound ledger tucked under one arm glares ancient Sump Baron Mother Gutter.]
[portrait: GUTTER, angry] Topsider! The ferry one! Quit gawking at the smoke and haul your boots up here!
[name: Mother Gutter] Meridian sent collared hounds down my stairs while my tenants were still washing dinner bowls!
[name: Mother Gutter] I've got one bad hip, one very irritated Muk, and an entire Directorate squad with shiny red collars — move!
```
**Barricade Tag Battle (`420`):**
```
Script: pbRegisterPartner(:SUMP_BARON, "Mother Gutter", 17)   # Skuntank 83, Toxapex 84, Muk 84
BATTLE: TrainerBattle.start(:MERIDIAN_DIRECTORATE, "Mallory", :MERIDIAN_DIRECTORATE, "Kade")
# Mallory (Arcanine 84, Corviknight 84, Houndoom 85) + Kade (Magnezone 84, Mabosstiff 84, Kingambit 85) on :CORROSIVE_MIRE.
[WIN: Mother Gutter's Muk surges forward in a rolling tide of sludge, shoving the sparking collared squad back down the stone landing! A Houndoom paws desperately at its own humming Synchro-Collar as its officer drags it into retreat.]
[portrait: GUTTER, neutral] Ha! Look at that — shiny topside boots don't grip well on Sump mud, do they?
[name: Mother Gutter] Don't relax, ferry-kid. They always pull back before they wheel out the iron Bastiodon wall.
[name: Mother Gutter] Get down to the Barons' Stair before somebody gets brave in the wrong spot.
```

### Map 425 — Barons' Stair: **Game Over `GO_INTO_THE_LINE`** *(100% POKÉMON-NATIVE! ZERO RIFLES!)*
```
[Down the Barons' Stair, a locked wall of Meridian iron BASTIODON marches steadily onto unarmed Nadir citizens carrying paper lanterns and bedsheets painted with the forty-one names of the dead.]
[Directly behind the iron Bastiodon wall hums a second rank of collar-overclocked MAGNEZONE and INTELEON, red Synchro-Collars pulsing in rigid lockstep as their sights track the open stone aisle!]
[Nyx's young courier with a crescent earring catches your sleeve tightly, chest heaving.]
[name: Courier] Not you! Stay back behind the crates!
[name: Courier] You're the one asset in this whole cavern Voss ordered taken breathing — if you step into the aisle, their handlers panic and the collars spike!
> Stay back beside the lanterns.
  [You hold fast beside the courier. Your Starter stays crouched low by your boots, fur raised. One pace short of the paper lanterns, the great Bell Tower of Aurel tolls ONCE — a deep bronze note vibrating through every stone tooth of the cavern.]
  [Behind the Directorate line, hundreds of fresh paper lanterns ignite on every upper balcony, catwalk, and cellar grate — thousands of quiet eyes looking down in dead silence. The Bastiodon wall halts, iron claws scraping stone, and slowly steps back.]
  [name: Courier] ...That's Nyx's bell. She's counting every face down here. Come on — Moon Market, quick.
> Pull free and step into the gap!
  [You wrench free into the empty stone aisle. Behind the Bastiodon wall, red Synchro-Collar lamps shriek an octave higher!]
  WARNING: Collar-overclocked Magnezone and Inteleon are locked onto the gap with Flash Cannon and Snipe Shot!
  [name: Courier] NOT YOU! Nyx swore if you—!
  > Step back! -> [Rejoins safe branch: Bell Tower of Aurel tolls once and halts the wall!]
  > Stand between them and force the gap open!
    [name: Shield-Captain] Hold! Hold the second rank! That's the Unimprinted asset!
    [name: Shield-Captain] Shields only — Bastiodon wall forward, take them alive!
    BATTLE (may be lost): TrainerBattle.start(:MERIDIAN_DIRECTORATE, "Renn", :MERIDIAN_DIRECTORATE, "Bray")   # Lv 85–86
    [Win or lose: the unarmed lantern crowd surges blindly behind you, slamming into the Bastiodon shield-line!]
    [name: Shield-Captain] Hold! Second rank, cut collar-lock! Kill the relay! HOLD—!
    [A rattled junior officer's Magnezone spikes wild crimson on pure Synchro-Collar reflex — one blinding white flash of an overloaded beam — total black!]
    Script: Prismfall.game_over(:GO_INTO_THE_LINE)
    # Epitaph: "They didn't choose. The collar did. Meridian called it a tragic accident, and meant it."
V138 = 1.
```

---

## Map 423 — Moon Market: **Nyx, Odessa & Nadir Independence** (`V138 == 1 → 3`)
```
[Cavern-street of secret-brokers' stalls — half scorched black, the rest ripped open to lay out clean lint and herbal poultices. High in the lantern rafters, Odessa's Corviknight banks through soot-clouds and drops two strapped Skyreach medicine crates straight into Nyx's waiting arms!]
[portrait: ODESSA, smug] Special delivery, shadow-queen. Sign the clipboard or I'm charging hazardous-airspace rates.
[portrait: NYX, deadpan] Three minutes late, Gale. Did the updrafts scuff your goggles, or did you stop to admire yourself in a puddle?
[portrait: ODESSA, neutral] Had to dodge two Meridian air-skiffs over the Brink and a rookery of angry Honchkrow — which, for the record, sounded a lot like you when you're hungry.
[Odessa drops smoothly down to the crate stack, grinning too wide while her eyes sweep over the scorched stalls and the soot smudged across Nyx's collarbone.]
[portrait: NYX, neutral] ...Wait. You kept them, then. Every grey envelope, every black crescent seal.
[Odessa freezes half a beat, eyes flicking sharply to you and back to Nyx before she covers it with a crooked smirk.]
[portrait: ODESSA, sad] Gale Post doesn't throw mail out, Calloway. ...Hey. You actually intact under all that velvet?
[portrait: NYX, neutral] Intact enough to notice your left wing-strap is frayed. Fix it before dusk or I'll send Weavile up there to ground you myself.
[portrait: ODESSA, smug] Look at her, caring in public. Careful — ruin your brand. Next crate's at dusk. Keep your neck whole till then, Nyx.
[Odessa vaults back onto her Corviknight's harness-rope and vanishes into the cavern rafters — hooking CB_ODESSA_NYX_2!]
[Nyx watches the rafters two seconds longer than she needs to, then turns to you — soot on her silk sleeves and dried blood on her knuckles that isn't hers.]
[portrait: NYX, neutral] Sweetheart. Every elevator up to Zenith has been packed to the ceiling since midnight, and here you are climbing down the wrong way.
[name: Nyx] I carried bodies until my arms stopped shaking. Forty-one of them.
[portrait: NYX, sad] Including Corvin's loud little clinic boy out in Mirefen. The one who used to bring my street kids oranges when he thought nobody was looking.
[portrait: NYX, angry] Underveil isn't printed on a single Accord map, \PN. For three centuries that was our favorite party trick.
[name: Nyx] Turns out when you aren't on the map, nobody topside loses sleep when Voss sends collared squads down the freight shafts to "clear the air."
[portrait: NYX, neutral] So this afternoon we do something gloriously, catastrophically stupid. Catch your breath, sweetheart — stay and watch.
V138 = 2.
```
- **Sidequest & EventMon Hooks (`420–423`):**
  - **`CB_ODESSA_NYX_2`:** Coordinate a covert medicine drop between Odessa's storm-skiff and Nyx's Moon Market runners — razor-sharp exes trading insults while quietly risking their lives for each other!
  - **`ZE_LETTERS_DOWN` Delivery:** Deliver Cogsworth's five commuter letters; the green door stands empty (*"She marched to the barricade with a cast-iron skillet — she's fine!"*).
  - **`NA_MOON_MARKET_DOGS`** & **`NA_GUTTER_DEBTS`** (Mother Gutter spar `Lv 85`).
  - **`SQ_ZARA_UNDERVEIL`:** Optional cameo encounter in Underveil's lower lantern alley.
  - **Gift EventMon:** Burned-stall vendor gifts **Morpeko "Market Day"** (`Lv 50`, Hunger Switch); **Glassfall Sliver #3** sold under a stall for one rumor.

### Moon Market Steps (`423`): **Declaration of Independence** (`V138 == 2 → 3`, `S149`)
```
[Every Sump Baron in Nadir stands bandaged behind Nyx on the black stone steps — Mother Gutter gripping her ledger, Mirefen marsh-fishers holding oars, lift-union mechanics in soot-blackened coveralls — facing a cavern packed wall-to-wall with lifted paper lanterns.]
[portrait: NYX, neutral] Zenith calls us the Sump. They call us lawless, uncounted, and convenient.
[name: Nyx] Fine. If we're outside their law, then we stop paying their rent!
[portrait: NYX, angry] From this hour, Nadir owes Zenith nothing — not one ton of slag, not one freight-lift shift, not one drop of oil, not one bowed head to the Directorate!
[name: Nyx] We built the columns holding their neon city out of the mud, and they repaid us with forty-one chalked names!
[portrait: NYX, smug] We are the Undercity — and the Undercity is independent!
[name: Nyx] No crown will sign it. Chancellor Hollis won't read it. Voss will laugh into his teacup. We know!
[portrait: NYX, angry] Say it anyway!
[The entire cavern roars it back — louder than thunder, lanterns rising like an upside-down sea of stars while Umbreon's rings blaze bright gold beside Nyx's boots!]
Switch S149 CH17_NADIR_INDEPENDENT = ON. Variable V111 NADIR_STATE = 3. V138 = 3.
```

### Comedy Scene Ch17 — **"The Price"** *(Strictly Between Independence & Gym 16!)*
*(Verbatim from `15_COMEDY.md` §4!)*
```
[portrait: NYX, smug] Everything in the Moon Market has a price, sweetheart. What secret do you crave?
> Where's the bathroom?
[bubble: NYX, shocked, shock] ...In three hundred years of Underveil, nobody has ever asked that.
[portrait: NYX, deadpan] Two hundred pokedollars. Seller's market. You've seen the Sump.
> I'll hold it.
[portrait: NYX, happy] *That's* the Nadir spirit.
```

---

## Gym 16 — The Hall of Whispers (`430–434`, `:NEW_MOON` Double Battle · Cap `86`)
- `430` Vestibule (sight in darkness) · `431` Gallery of Shadows · `432` Vault (knowledge shifts walls) · `433` Arena · `434` The Ledger (optional Mastery: Magical Seed ×2 + Black Glasses).
- **Gym 16 Trainers (6, Lv 82–85):** Burglar ×2, Gambler, Rocker, Hollow Defector, Informant.

### Map 433 — First Entry: **Shadows Bite First (`:CH17_NYX_SAKUGA`)** *(Switch-Gated, Before Gym 16 Battle)*
```
[The instant you step through the obsidian doors of Map 433 — Hall of Whispers, a Meridian Directorate breach-officer blows the side grate inward behind a red-collared, overclocked GOLURK! Heavy stone feet stomp straight onto Nyx's crimson carpet, its core whistling with crimson Flash Cannon static.]
[name: Directorate Breacher] Warden Calloway! Underveil's unauthorized broadcast is over! Golurk — Shadow Punch, flatten the dais!
[Unhurried, NYX steps down the crimson carpet without even unbuttoning her velvet coat. A smirk touches one corner of her mouth.]
[portrait: NYX, smug] Muddy boots on my runner, and a collared tin soldier to boot. Zoroark, Weavile — show him the door.
CUTSCENE: pfm_cutscene(:CH17_NYX_SAKUGA)
  # Live-map Sakuga v3 choreography on Map 433 Hall of Whispers crimson carpet:
  # Overclocked Golurk swings Shadow Punch and charges Flash Cannon; Nyx's Zoroark shatters its aim with Illusion & Night Daze,
  # while Weavile weaves through the blast with Ice Shard and finishes it cleanly with a crimson-silver Night Slash!
[The overclocked Golurk crashes to one knee, collar sparking dead; the rattled Directorate officer recalls it in a panic and scrambles back up the freight grate.]
[portrait: NYX, smug] Tell Voss his freight-shaft toys cost more than they're worth.
[portrait: NYX, neutral] Down here, shadows bite first.
```

### Map 433 — Warden Nyx Calloway (`Dark`, Double Battle, Full 6-Mon · Cap `86`)
```
[A circular obsidian floor lit only by hanging crescent mirrors, a fresh scorch-mark still cooling along the crimson carpet. Nyx leans lazily against the far pillar, velvet coat unpinned, her Umbreon and Weavile pacing twin circles through the shadows.]
[portrait: NYX, smug] Forgive the scorch-mark on the carpet, sweetheart — Meridian's house-call left soot on my hem.
[name: Nyx] Sixteen doors down, and you still walk into a dark room right behind a Directorate raid without checking the corners.
[portrait: NYX, neutral] Nothing on my floor is what it looks like. Not the shadows, not the mirrors, not me — and certainly not whatever is sitting quietly behind your ribs.
[name: Nyx] If you're diving into drowned Aurelia tonight, you need eyes that don't blink when a lie smiles at you.
[portrait: NYX, smug] Let's see which of us hides better in the dark.
BATTLE: Prismfall.gym_battle(pfm_gym(:LEADER_NYX), double: true)
# LOCKED Full 6-Mon Shadow-Broker Double Team (Cap 86) on :NEW_MOON:
# Weavile (83) + Honchkrow (83) · Grimmsnarl (84) + Umbreon (84)
# Tyranitar (85) + Ace: Zoroark (86 — Illusion doubles mind-games!)
```
- **Mid-battle (Zoroark's Illusion shatters):** `[bubble: NYX, smug, sparkle] Oh, look — the mask drops. It always does.`
```
[WIN: Zoroark bows with a sly flick of its mane as the crescent mirrors brighten softly. Nyx applauds slowly, three crisp claps.]
[portrait: NYX, neutral] Paid in full, sweetheart. Not a coin short.
[name: Nyx] Take the Umbra Seal. Sixteen down — only Gloaming and the Dragons left between you and Crownhaven.
RECEIVE: UMBRA SEAL (Badge 16 — Unlocks Act V Player Level Cap 88!) & TM79 DARK PULSE.
V138 = 4.
```

---

## Nyx's Ledger Door (`423`): **Bargain & Family Sin** (`V138 == 4 → 5`)
```
[Back in Nyx's private office behind the Hall of Whispers, she unrolls a heavy oilskin blueprint across her desk — Crownhaven's eighteen-sided Meridian Prism Arena marked in red chalk.]
[portrait: NYX, neutral] Business, before we get our shoes wet.
[name: Nyx] I hold Meridian's sub-floor wiring schematics for Crownhaven's new arena. Every relay switch, every cable trench, every locked room beneath the stands.
[portrait: NYX, smug] Give that roll to Professor Larch, and we can cut Voss's grid clean without shedding a drop of blood.
[name: Nyx] My price is one secret — yours. Not the dock-scanner gossip. The real one you're about to learn beneath the water tonight.
> Trade your secret for the arena schematics. (trade)
  Script: pf_choose(:ch17_nyx, :trade)   # sets NYX_BARGAIN_TAKEN (clean comm-cut in Ch21!)
  [portrait: NYX, happy] Lovely. I love a customer who understands fair market value.
  [name: Nyx] I'll collect tonight when the mud clears. Take the oilcloth roll.
  RECEIVE: ARENA SCHEMATICS (Key Item).
> Refuse the bargain. (refuse)
  Script: pf_choose(:ch17_nyx, :refuse)
  [portrait: NYX, deadpan] Oh, fine. Keep your mystery wrapped in velvet.
  [name: Nyx] Then I'll just have to kick Voss's relay doors in sloppily at the worst possible moment and ruin a perfectly good coat.
[As you turn toward the exit, Nyx stays still with one bare hand pressed flat against her carved crescent-moon doorframe. Every trace of banter leaves her voice.]
[portrait: NYX, sad] Wait, \PN. Don't leave thinking I'm cleaner than I am.
[name: Nyx] House Calloway didn't start out running pawnshops in the dark. We were Princess Maren's Royal Guard.
[name: Nyx] Three hundred years sworn to keep Drowned Aurelia's air-door shut and forgotten.
[portrait: NYX, angry] Two years ago, Aurelian Voss sat across this exact desk, drank my tea, and bought the way in from me for half a million and a promise to keep the Sump pumps running.
[portrait: NYX, sad] Everything feels like "just a door" when you sell doors for a living.
[name: Nyx] Go on down to Edda's barge. I'll be right behind you once I square accounts with my own conscience.
V138 = 5.
```

### Optional Branch — **Map 838 Accord Archive** (`standing(:ACCORD) >= 4`, `V138 == 5 → 6`)
```
[Behind the Coastwatch cliff door on Map 821 sits a bone-dry stone vault stacked with oilskin cases. Sitting hunched over a reading desk with his enormous forge-scarred hands spread flat across yellowed parchment waits Brann Holloway. His Coalossal rumbles low beside the doorway, radiating dry heat.]
[portrait: BRANN, sad] ...Thought I heard your boots on the gravel, kid. Close the door. Damp ruins old ink.
[name: Brann] Princess Maren's original Secret Articles. Locked behind three seals since AF 20 so the seven crowns wouldn't panic.
[portrait: BRANN, neutral] Listen to an old blacksmith who kept his mouth shut too long: the Festival Tuning doesn't just quiet the Plates. It drinks the Sovereign holding the Crown.
[portrait: BRANN, sad] After AF 290, Valen brought the cracked Crown to my forge in the dead of night. Asked me to reset the stone.
[name: Brann] I weighed that stone on my own brass scales, kid. I knew to the grain a splinter was missing. And I never once asked him where it went, because I didn't want to hear his answer.
[name: Brann] Valen's left arm is solid crystal clear to the collarbone now. Weeks left. Maybe days.
[portrait: BRANN, neutral] Take Maren's first Hymn page. The choir cut the bottom lines out two centuries back — Celestine in Gloaming knows the rest. Go.
RECEIVE: MAREN'S HYMN PAGE (Key Item). V138 = 6.
```

---

## Maps 424, 824, 825 — **The Dive Into Drowned Aurelia** (`V138 >= 5 → 7`)
```
[Map 424 — Sump Docks. Black water laps gently against sunken sandstone arches never seen since AF 0. Captain Edda holds the brass tiller of a squat Gale Post dive barge while Sahar Ostrand checks copper helmet latches with trembling excitement.]
[portrait: SAHAR, happy] Three hundred years under silt and salt, and the Fault drained forty feet of water in one night!
[name: Sahar] Do you have any idea how many textbooks I get to throw into a furnace tomorrow?! Every line of the Unown murals at Duneholt points straight down there!
[portrait: EDDA, neutral] Settle down, professor-lady, or you'll drop my best wrench over the gunwale.
[name: Edda] Same rules I gave your mother on that night ferry ten years ago, sprog: go down, check your knots, come back up. Tide tables don't wait for heroes.
[Edda pauses, her thumb brushing the Lapras tattoo on her forearm as she looks at you over the lantern glow.]
[portrait: EDDA, sad] ...Ines hummed the whole crossing out of Velmora, you know. Terribly off-key whenever the waves hit the hull. Said it kept you asleep.
[portrait: EDDA, neutral] Keep your wits about you down there. Whatever's waiting in that gold mud isn't done with either of you.
[portrait: SAHAR, sad] And listen to me very carefully: do NOT touch anything forged of Gilder gold.
[name: Sahar] Aurelius's artificers bound Imprint-reflexes into the throne room itself. Gilder gold *wants* things. Dive ready? Let's go!
V138 = 7.
```
- **Drowned Spires (`824`, `:UNDERWATER` Dive):** Submerged golden terraces and defaced statues of King Aurelius. Free ancient static **Relicanth "Old Gilder"** (`Lv 78`, Rock Head). Optional cameo **`SQ_AMARIA_TITANIA` ("Deliverer")** opens in the lower flooded hall after Gym 16 (Double Battle `Lv 88`, Lapras "Deliverer" & Aegislash). Optional side-area **Ironbloom (`828`, `:BLEED`)** holds flowering rust, Scientist Rennick (`Lv 84`), and **Glassfall Sliver #5**.
- **Critical Guardian (`824` Terrace Gate — Past-Cap `Lv 86–87`!):**
  ```
  [A colossal Gilder-forged GOLURK stirs out of the silt across the vaulted terrace arch, ancient lapis seal flaring amber across its chest!]
  [portrait: SAHAR, shocked] Three hundred years at the bottom of the sea — and nobody ever lived long enough to tell it to stand down!
  [name: Sahar] Watch the current — those constructs still think we're trespassing in King Aurelius's courtyard!
  WARNING: PAST-CAP GUARDIAN! Terrace Warden fields Lv 86–87 Gilder Constructs (Player Cap: 86)!
  BATTLE: TrainerBattle.start(:GILDER_AUTOMATON, "Terrace Warden")
  # Bronzong 86, Klinklang 86, Gholdengo 86, Golurk 87 on :UNDERWATER.
  ```
- **Air Halls (`825`, `:CAVE`):** Dry vaulted chambers sealed by ancient air-locks; the unlocked **Calloway Door** scratched freshly with a crescent moon; static **Klefki "Doorkeeper"** (`Lv 78`, Prankster).

---

## Map 825 — Aurelia, the Air Halls: **The Blossom** *(Voice-Polished — story weak-spot fix #2, design/STORY_WEAK_SPOTS.md)*
```
[Map 825 — a drowned stone colonnade, silver air-pockets trembling against the vaulted ceiling. JUNO waits beside a fluted pillar with a single white Bride Tree blossom pinned to her collar. Slow boots echo on wet marble behind you: KESTREL, the Meridian Resonance Gauntlet humming low and dark along his left sleeve.]
[portrait: KESTREL, neutral] Voss wants \PN kept clear of the Sun Court. I'm telling you early so you can ignore it properly.
[portrait: JUNO, neutral] You climbed all the way under the sea to hand us an order you knew we'd ignore.
[portrait: KESTREL, sad] ...Yeah.
[Juno unpins the white blossom from her collar and holds it out across the wet stone. Kestrel stares at it without moving his hand.]
[portrait: JUNO, sad] Plucked from the Bride Tree. Never wilts, never drops. Aunt Elin always said that was the cruelest trick about it.
[name: Juno] Hold onto it until you're ready to let something go. Then give it back to me.
[Kestrel reaches out with his gauntleted left hand and lifts the stem between two brass-plated fingers — absurdly gentle with the petals — before turning back up the dark stair without another word.]
[portrait: JUNO, sad] He held it like one wrong squeeze would crush it.
> "He'll give it back."
  \pf[PLAYER, happy] He'll give it back.
  [Juno watches the empty stair for a long second, her fingers still resting where the pin was.]
  [portrait: JUNO, happy] I know he will. I just don't know what he's going to have to break first.
> "Are you all right?"
  \pf[PLAYER, neutral] Are you all right?
  [portrait: JUNO, neutral] Not really. Ask me again once we see what's behind that door.
```

## Map 826 — **THE SUN COURT OF DROWNED AURELIA** *(ACT IV CLIMAX — STRICT NO-JOKES ZONE! `V138 == 7 → 10`)*
```
[A vast, bone-dry dome of hammered gold, lapis, and eighteen dark Plate-lamps ringing a sunken throne. Sahar raises her brass flare-lantern, illuminating six towering mosaic murals encircling the chamber:]
[Mural 1: The Blight starving Aurelia's wheatfields. Mural 2: The Two Weathers — crimson Groudon and cobalt Kyogre roused beneath King Aurelius's banner. Mural 3: The Gilded Chain looping around a radiant eighteen-hued god. Mural 4: The Calling. Mural 5: Arceus shattering itself apart as the sea cliffs collapse over Aurelia. Mural 6: Young Princess Maren pulling one colorless splinter out of the broken golden hand!]
[portrait: SAHAR, shocked] Look at the sixth panel... Maren wasn't fleeing the chain. She was hiding the heart of it!
[At the center of the marble floor rises an open, door-sized golden hand — the KEYSTONE CRADLE — its central palm socket sheared cleanly across.]
[As you step toward the marble plinth, your foreign Starter pops from its Poké Ball, ears pinned forward, whining softly at the eighteen dark lamps. Beneath your coat, your star-shaped chest scar ignites blazing colorless light!]
[SFX: Resonant crystalline chime! One by one, ALL EIGHTEEN PLATE-LAMPS ignite around the Sun Court dome in a rising eighteen-note harmonic chord — Fighting, Normal, Bug, Water, Electric, Ground, Poison, Fire, Grass, Ice, Flying, Psychic, Rock, Ghost, Steel, Dark, Fairy, Dragon!]
[Wet footsteps gasp on the Calloway stair behind you — soaking wet in a borrowed dive suit, velvet hair dripping over pale cheeks, stands Nyx!]
[portrait: NYX, shocked] Oh...
[portrait: NYX, sad] Oh, darling. All eighteen lamps answered at once. You aren't carrying a key — you're the missing piece.
[Sahar drops to both knees beside the cradle inscription, spectacles fogging, her voice shaking with a scholar's awe.]
[portrait: SAHAR, neutral] "Here rests the One that is every color and none — the heart of the Eighteen."
[portrait: SAHAR, sad] The Legend Plate, \PN. Arceus's own heart.
[name: Sahar] When Valen's Crown cracked in AF 290, the splinter didn't vanish — it lodged beneath your ribs!
\pf[PLAYER,neutral] ...I know. I think I always knew. Every time a Bleed Veil let me walk through... I just didn't have the word for it.
Switch S148 CH17_SHARD_NAMED = ON. V138 = 8.
```
- **Game Over `GO_THE_THRONE` ("The Throne"):** Approaching the Gilded King's throne behind the cradle prompts Sahar's plea (*"Don't touch anything gold!"*) + `WARNING: The armrests' golden fingers are twitching.` Sitting anyway closes the golden hands over your wrists as the Sun Court seals: `Prismfall.game_over(:GO_THE_THRONE)` *(Epitaph: "You fit perfectly. That was the problem the Gilders were trying to solve.")*.

### **Aurelian Voss & Project NULL (`Silvally`) Unveiled** (`V138 == 8 → 9`)
```
[SFX: Shrieking plasma torch! White arcs carve a clean circle through the far vault wall. A pressurized Meridian breach-bell docks flush into the dry air hall, steam hissing across the lapis tiles.]
[Stepping through without armor, without guards at his elbow, immaculate charcoal coat dry as midday, comes Aurelian Voss — carrying nothing but his calm smile. Pacing silently at his left heel walks a sleek, unmasked synthetic chimera whose blazing silver RKS crest flickers rapidly through all eighteen hues of the lit Plate-lamps: PROJECT NULL — SILVALLY!]
[portrait: VOSS, happy] Oh, look at that chord. Ten years of Duneholt telemetry and Cogsworth models — none of it compares to hearing all eighteen lamps sing live.
[Voss snaps two fingers softly to keep Silvally at heel — yet Silvally DOES NOT STOP. Breaking formation on its own, the synthetic chimera paces quietly forward across the marble, ignoring Voss's raised hand, and lowers its horned head right in front of YOUR foreign NULL Starter!]
[Your Starter plants its paws half a pace ahead of your boots, bristles for half a breath — then softens, leaning forward to touch noses with Silvally. Instantly, Silvally's frantic eighteen-color static slows into one calm, colorless pulse — a caged outsider recognizing a free outsider!]
[portrait: SAHAR, shocked] ...It broke formation. Look at its crest — it's matching their Starter's pulse!
[portrait: VOSS, neutral] Curious. Even the mirror knows an original when it smells one. Heel, NULL.
[Silvally hesitates a single telling heartbeat, glancing back once at your Starter with a low, metallic hum before stepping reluctantly back beside Voss's coat.]
[portrait: VOSS, neutral] Meet Project NULL — Silvally. Humanity's synthetic heart, engineered from scratch to replicate Multitype without asking heaven for a favor.
[name: Voss] A clean mechanical bridge so no living Sovereign ever turns to glass holding a cracked Crown again.
[name: Voss] Think of Velmora like a winter boiler house, \PN. Three hundred years ago, an absent god dropped eighteen unstable pressure-valves across a continent and walked away.
[name: Voss] When a pipe freezes in Rimeholt, infants die before dawn. When an aquifer dries in Duneholt, whole caravans starve. Every Lattice I built kept a ward lit and a furnace breathing!
[portrait: NYX, angry] Tell that to the forty-one chalked names sitting under my stairs, Voss! Tell that to Corvin's clinic boy!
[portrait: VOSS, sad] Mirefen was an operational tragedy caused by an overclocked Synchro-Collar — and I will personally dismantle that command line before sunrise.
[portrait: VOSS, neutral] Yet ask yourself why Nadir lives in mud while Zenith burns coal, Nyx. Because we are begging scraps off eighteen wild Plates instead of governing them!
[name: Voss] House Aurel. My bloodline. When Aurelia drowned, my ancestors didn't run — we changed our surname and kept our notebooks.
[portrait: VOSS, neutral] AF 290 was my resonance array. My dials, wired beneath the Basilica floor. I didn't intend to fracture Valen's Crown —
[portrait: VOSS, sad] — yet from that single hairline fracture, I learned how to finish what King Aurelius started without drowning a single city.
\pf[PLAYER,angry] My mother died in exile because of your dials. And Professor Larch walked out of your lab because she saw what your Lattices do!
[For three sharp, startling seconds, Aurelian Voss's legendary calm cracks clean down the middle. His jaw tightens; the velvet vanishes from his voice, exposing the raw, centuries-old pride of House Aurel.]
[portrait: VOSS, angry] Imelda walked out with half an equation and left me holding a freezing continent!
[name: Voss] Three hundred years the Accord turned my family into a cartoon villain in a banned stage play — while warming their royal fingers over the very power grids our minds built!
[name: Voss] Your mother Ines carried a Choir tuning-fork across the strait because Valen was too cowardly to mend the Crown himself! She wilted ten years on a foreign dock because a broken god couldn't be bothered to pick up its own furniture!
[Silence rings through the dome. Silvally shifts uneasily behind Voss's heels. Voss catches his breath, lets it out slowly, and smooths both charcoal cuffs back into immaculate stillness.]
[portrait: VOSS, neutral] ...Forgive me. Twenty-five years of patience wears thin near the finish line.
[He taps his breast pocket — then gestures politely toward the Meridian Badge Case clipped at your hip.]
[portrait: VOSS, neutral] Every seal you earned mapped your Legend shard's exact harmonic signature straight into my Arbiter Engine.
[name: Voss] You carried my key through eighteen doors. Sixteen down, two to go.
[He steps forward and extends an open hand, palm up — mirroring the giant golden Keystone Cradle behind him.]
[portrait: VOSS, sad] Look at what Valen's silence cost your mother. Look at what the Bleed cost Dex, Aunt Elin, and Wenlow.
[name: Voss] Stand with me at the Festival, \PN. Let me finish the Engine. Let me fix the god — so no fifteen-year-old ever pays its debt again.
```
**MAJOR CHOICE `:ch17_voss_offer`**
```
> Refuse his hand. (refuse)
  Script: pf_choose(:ch17_voss_offer, :refuse)
  \pf[PLAYER,angry] You don't want to heal Velmora. You want to own the switch.
  [portrait: VOSS, neutral] You've known the truth for five minutes, \PN. I've carried the math for twenty-five years.
  [name: Voss] Win your last two seals and look closely at what Valen has left. I'll ask again when you've caught up.
> Feign agreement. (feign)
  Script: pf_choose(:ch17_voss_offer, :feign)   # sets VOSS_FEIGNED (weakens Silvally's opening sync in Ch21!)
  \pf[PLAYER,neutral] ...Show me the rest at Crownhaven. I'll hear you out.
  [portrait: VOSS, happy] I know you might be lying to buy time. Everyone lies the first time they look at a real machine.
  [name: Voss] Come anyway. Even a reluctant key turns the lock cleanly.
> Accept — take his hand and mean it. (accept)
  Script: pf_choose(:ch17_voss_offer, :accept)   # sets VOSS_ACCEPTED (opens Concord Dawn!)
  [You step forward and clasp his warm, steady palm. Behind you, Nyx inhales sharply; Sahar stares at the marble in silent dismay.]
  [portrait: VOSS, sad] ...Thank you.
  [name: Voss] Twenty-five years, \PN — not even Imelda ever took my hand once she saw the whole blueprint. I won't waste this.
V138 = 9.
```

### **Rear-Guard Boss Clash — Kroll or Quent** *(Past-Cap `Lv 88–89` vs. Cap `86`! `V138 == 9 → 10`, `S147`)*
```
[Behind Voss, heavy Meridian salvage cables hook smoothly beneath the golden Keystone Cradle, hydraulic winches humming as the giant gilded hand lifts off its pedestal toward the breach-bell!]
[portrait: SAHAR, angry] Stop! That cradle is three hundred years of irreplaceable—!
[portrait: VOSS, neutral] It's an engine housing, Doctor Ostrand. My associate will hold the door while we secure it.
[if !KROLL_EXPOSED_CH13]
  [Sabine Kroll strolls through the steam smiling brightly, tapping a Meridian keycard against her cheek.]
  [portrait: KROLL, smug] Still nobody topside believes a word you say, kid — even with Rook's shiny tape!
  [name: Kroll] Let's keep you busy down here while the boss wraps up Crownhaven's lighting!
  WARNING: PAST-CAP ADMIN CLASH! Sabine Kroll fields Lv 87–89 Pokémon (Player Cap: 86)!
  BATTLE: TrainerBattle.start(:MERIDIAN_KROLL, "Sabine", 1)
  # Full 6-Mon Team on :CAVE: Weavile 87, Drapion 87, Crobat 88, Zoroark 88, Kingambit 88, Mega Absol 89!
[else]
  [Dr. Percival Quent practically skips through the breach-door clutching a glowing oscilloscope, giggling behind his spectacles.]
  [portrait: QUENT, happy] Oh, oh, OH! Your Legend resonance just peaked off my scale!
  [name: Quent] Don't move a muscle — hold still one tiny second while Porygon-Z captures a baseline reading!
  WARNING: PAST-CAP ADMIN CLASH! Dr. Quent fields Lv 87–89 Pokémon (Player Cap: 86)!
  BATTLE: TrainerBattle.start(:MERIDIAN_QUENT, "Percival", 2)
  # Full 6-Mon Team on :CAVE: Electrode 87, Reuniclus 87, Klinklang 88, Magnezone 88, Rotom-Heat 88, Porygon-Z 89!
[WIN: Through the resealing breach-hatch, the giant golden hand vanishes into green water inside Voss's submersible. Silvally lingers one last second at the glass porthole, staring directly at your Starter before the steel shutter slides closed.]
[portrait: VOSS, neutral] Win your last two badges, \PN. Gloaming and Wyrmrest.
[name: Voss] I'll see you at the coronation.
Switch S147 CH17_AURELIA_DONE = ON. V138 = 10.
```

---

## Maps 423 & 424 — **Ysolde's 41 Lanterns, Brann's Confession & "Thirty Days"** (`V138 == 10 → 13`)
```
[Map 423 — Moon Market steps at dusk. Forty-one warm blue-gold Gravenmoor lanterns glow all the way up the wet stone tiers — one for every fallen resident of Nadir, including Wenlow. At the top step stands Warden Ysolde Ashgrave in black lace, touching a taper to the forty-first wick while her Chandelure bows its flames low.]
[portrait: YSOLDE, neutral] Forty-one. One for every name. The Hospice sent the tallow down before noon.
[name: Ysolde] The dead shouldn't wait in the dark just because topside cut the cable.
[She straightens slowly, lantern-light warming her tired eyes, and speaks softer — just for you.]
[portrait: YSOLDE, sad] ...Is Kestrel eating? You'd know better than I would.
[name: Ysolde] He stopped opening my letters after Vane Hall. Tell me if he's sleeping at least.
[You shake your head gently. Ysolde lowers her gaze and nods once, as if that were an answer too.]
[portrait: YSOLDE, sad] Stubborn boy. Takes straight after Morwen. When you see him in Gloaming... don't let him carry that guilt alone.
V138 = 11.

[Map 424 — Sump Docks at dawn. Sitting hunched on a damp iron mooring bollard with red eyes and coal-dust in his braided beard waits Brann Holloway.]
[if Archive branch done]
  [portrait: BRANN, sad] I knew it was your splinter down in the Archive before the Sun Court lamps ever sang, kid.
  [name: Brann] Should've told you straight out instead of hiding behind Maren's old ink.
[else]
  [portrait: BRANN, sad] Forgive an old coward, kid. I should've spoken up back in Cindervault.
  [name: Brann] The Festival Tuning is real — the Crown kills every Sovereign who wears it, inch by crystal inch.
  [name: Brann] When Valen brought me the cracked Crown after AF 290, I knew a splinter was gone. Never had the nerve to ask whose ribs it hid in.
[portrait: BRANN, sad] Sovereign Valen's left arm is solid crystal clear to the shoulder. Weeks left — maybe less.
[portrait: BRANN, neutral] He made me swear to give you his exact words before you head south:
[name: Brann] "Win your last two badges. Then come to Crownhaven and sit across from me. I'll tell you everything."
V138 = 12.

[Night settles over the Sump Docks. Nyx leans against a bollard, Sahar huddles in a salt-stained wool blanket clutching her charcoal rubbings, Captain Edda taps ash from her pipe, and [if ROWAN_ALIVE] Rowan sits quietly beside the crates. Far below the black water, eighteen faint hues fade out one by one.]
[portrait: NYX, neutral] Let's tally the ledger before you climb out of my basement, sweetheart.
[name: Nyx] Meridian wants you in that arena as a fuse. The Accord wants you in that arena as a lock.
[if ROWAN_ALIVE]
  [portrait: ROWAN, sad] And half the Hollow still wants you as a hammer — though my Lanterns will stand with you, child.
[else]
  [name: Nyx] The Hollow wants you there as a hammer.
[name: Nyx] Two warring kings want your badge case under their banner, and a sleeping god is waiting to see what you do with its heart.
[portrait: NYX, sad] Thirty days, sweetheart. Every power in Velmora is sitting in one room waiting for a fifteen-year-old to walk through the curtain.
[portrait: SAHAR, neutral] No pressure, obviously. Just three hundred years of history on one pair of boots.
[portrait: EDDA, neutral] Quit rattling the sprog, both of you.
[portrait: EDDA, happy] Thirty days is plenty of time to win two seals, break a war, and pick your own mind.
[name: Edda] We'd best make sure you walk into Crownhaven on your own two feet — just like your mum wanted.
[Your Starter steps cleanly beside your knee, looking up toward the distant stairs leading back to sunlight.]
[anim: slow fade to black]
TITLE CARD: END OF ACT IV — THE DROWNED CROWN.
V138 = 13. Variable V101 STORY_ACT = 5. Variable V102 STORY_CHAPTER = 18.
CHAPTER CARD: Chapter 18, "The Hymn of Return" (ACT V · SOVEREIGN — Player Level Cap 88 unlocked!).
```

---

## Event, Sidequest & Roster Checklist (Chapter 17)
- **All 9 Sidequests (`16_SIDEQUESTS_AND_BONDS.md`) Hooked:** `NA_MOON_MARKET_DOGS` (`423`), `NA_GUTTER_DEBTS` (`423`), `AS_FORGE_REMEMBERS` (15+ Seals), `AS_OLD_CINDER` (Ashkaar), `AS_BRAZIER_WRIT` (Ashkaar), `OS_TYRANT_HEART` (Ossaria), `SQ_AMARIA_TITANIA` ("Deliverer" cameo, `824`), `SQ_ZARA_UNDERVEIL` (`420/423`), `CB_ODESSA_NYX_2` (`423`) + `ZE_LETTERS_DOWN` delivery (`420`).
- **Regular Trainers (17, Lv 81–85, Standard baseline):** `832` (2), `820` (3), `821` (3), `822` (2), `828` (1), Gym 16 (6).
- **Major / Boss Fights (Full 6-Mon / Past-Cap):** Barricade Tag PC + Mother Gutter (`84–85`), Gym 16 Nyx Double (`83–86`, Cap `86`, Ace Zoroark), Terrace Warden Gilder-Automaton (`86–87`), Sun Court Admin Kroll or Quent (`87–89` vs Cap `86`), optional Amaria & Titania cameo (`88`).
