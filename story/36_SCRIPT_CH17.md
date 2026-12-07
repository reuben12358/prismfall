# Script: Chapter 17 — "The Drowned Crown" (Underveil After the Raid, Gym 16 Nyx Calloway, Drowned Aurelia Sun Court, Legend Plate Named, Voss & Project NULL Silvally · END OF ACT IV)

> **Final playable script** for Chapter 17, closing **Act IV — The Drowned Crown** (2026-12-07 Story Reboot).
> **Scope:** **Midstair** (`830`), **The Brink** (`832`, `:STORMFRONT`), **The Hanging Stair** (`820`, `:SCRAPYARD`), **The Drownings** (`821`, `:WATER_SURFACE`) & **Under the Drownings** (`822`, Dive), **Underveil** (`420–425` Lantern Tiers, Moon Market, Sump Docks, Barons' Stair), **Gym 16 — Nyx Calloway** (`430–434` Hall of Whispers, `:NEW_MOON` Double Battle), **Accord Archive Branch** (`838`), **Drowned Aurelia** (`824` Drowned Spires, `825` Air Halls, `826` Sun Court), and optional **Ironbloom** (`828`, `:BLEED`).
> **Player Level Cap:** **`86`** (beating Gym 16 Nyx Calloway awards the **Umbra Seal** and unlocks **Act V Cap `88`**!).
> **Past-Cap Law (Act IV — Standard Story Mode ONLY):** Every major trainer fields **6 Pokémon**. Key story battles exceed your player cap (`86`): **Terrace Warden Gilder-Automaton (`Lv 86–87`)**, **Sun Court Rear-Guard Admin Kroll or Quent (`Lv 88–89` vs. Cap `86`!, Full 6-Mon)**, and optional cameo **Amaria & Titania (`Lv 88`)**!
> **100% Pokémon-World Soul (CRITICAL):** Strictly Pokémon, Moves, Synchro-Collars, and Plate/Lattice tech throughout! On the Barons' Stair (`425`), rebuilt **`GO_INTO_THE_LINE`** features Meridian's iron **`Bastiodon`** shield-wall backed by **collar-overclocked `Magnezone` & `Inteleon`** locking `Flash Cannon` / `Snipe Shot` onto the gap — triggering an involuntary collar-reflex beam if you force the crowd forward (*"They didn't choose. The collar did."*).
> **Sources:** `07_ACT_IV.md`, `03_CAST.md`, `09_MYSTERIES_FORESHADOWING.md`, `10_CHOICES_ENDINGS.md` (`:ch17_nyx`, `:ch17_voss_offer`, `GO_INTO_THE_LINE`, `GO_THE_THRONE`), `15_COMEDY.md` (Ch17 `"The Price"` + Strict No-Jokes Zones at Barricades & Sun Court), `16_SIDEQUESTS_AND_BONDS.md` (`NA_MOON_MARKET_DOGS`, `NA_GUTTER_DEBTS`, `AS_FORGE_REMEMBERS`, `AS_OLD_CINDER`, `AS_BRAZIER_WRIT`, `OS_TYRANT_HEART`, `SQ_AMARIA_TITANIA`, `SQ_ZARA_UNDERVEIL`, `CB_ODESSA_NYX_2`).

## Conventions
- **Portrait Cast (Multi-Expression `CAST`):** Nyx, Odessa, Sahar, Edda, Rook, Voss, Kroll (or Quent), Ysolde, Brann, Rowan (if `ROWAN_ALIVE`), plus 1-portrait side cast: Mother Gutter (`GUTTER`), and PC (`\pf[PLAYER,...]` at the Legend Plate cradle).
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

## Maps 830, 832, 820, 821, 822 — The Drowned Road
```
(Map 830 — Midstair. Torn lift-union banners flap over stalled cages. Rook holds the return button.)
[portrait: ROOK, sad] I'm heading back topside. If I held the tape, I'm smiling on screen by nine.
[name: Rook] Even if I leaked it — somebody up there has to remember what this smoke smelled like.
(He gives your shoulder one tight squeeze and rides back up into Zenith's glare.)
```
- **The Brink (`832`, `:STORMFRONT`):** Cliff lip overlooking drained mud-flats where the Sump once stood, exposing drowned Aurelian spires below Underveil; **Glassfall Sliver #1**; 2 trainers (`Lv 81`: Bird Keeper Wren, Ace Trainer Ottoline).
- **The Hanging Stair (`820`, `:SCRAPYARD`):** Chain-ladders bolted down the cliff as Nadir refugees climb upward past you; **Glassfall Sliver #2** atop scrap-tower; 3 trainers (`Lv 81–82`: Lift-Hand Cobb, Punk Ruin, Hollow Medic Iver).
- **The Drownings (`821`, `:WATER_SURFACE`) & Under the Drownings (`822`, Dive):** Stranded fishing boats, drying kelp, Coastwatch cliff door to `838` Accord Archive; **Glassfall Sliver #4** on seabed; 5 trainers (`Lv 82–83`).
  - `[name: Mudlark] Fault pulled the Sump's plug overnight. Ledgers, bones, a piano — keeping the piano.`

---

## Maps 420 & 425 — Underveil Barricades & Rebuilt **`GO_INTO_THE_LINE`** *(STRICT NO-JOKES ZONE! `V138 == 0 → 1`)*
```
(Underveil — lantern-lit towers crowning drowned Aurelia beneath the Dread Plate's eternal night. Today the stairs choke with smoke. Shattered lanterns crunch underfoot; forty-one sheeted bodies line the Tier wall.)
(Across the first stair spreads a towering wall of sludge — a colossal MUK. Perched atop the barricade with a heavy ledger under one arm glares ancient Sump Baron Mother Gutter.)
[portrait: GUTTER, angry] Topsider! The ferry one! Get up here — I've got one Muk and a whole squad!
```
**Barricade Tag Battle (`420`):**
```
Script: pbRegisterPartner(:SUMP_BARON, "Mother Gutter", 17)   # Skuntank 83, Toxapex 84, Muk 84
BATTLE: TrainerBattle.start(:MERIDIAN_DIRECTORATE, "Mallory", :MERIDIAN_DIRECTORATE, "Kade")
# Mallory (Arcanine 84, Corviknight 84, Houndoom 85) + Kade (Magnezone 84, Mabosstiff 84, Kingambit 85) on :CORROSIVE_MIRE.
(WIN: Mother Gutter's Muk surges forward, pushing the collared Directorate squad back down the landing!)
[portrait: GUTTER, neutral] Held for now. They'll bring the Bastiodon shield-wall next.
```

### Map 425 — Barons' Stair: **Game Over `GO_INTO_THE_LINE`** *(100% POKÉMON-NATIVE! ZERO RIFLES!)*
```
(Down the Barons' Stair, a locked wall of Meridian iron BASTIODON marches steadily onto unarmed Nadir citizens carrying paper lanterns and sheets painted with the names of the dead.)
(Directly behind the iron Bastiodon wall hums a second rank of collar-overclocked MAGNEZONE and INTELEON, red Synchro-Collars pulsing as their sights lock onto the open aisle!)
(Nyx's young courier with a crescent earring catches your sleeve tightly.)
[name: Courier] Not you! You're the one thing they want alive — don't force the gap!
> Stay back beside the lanterns.
  (You hold fast. One pace short of the lanterns, the great Bell Tower of Aurel tolls ONCE through the cavern. Behind the Directorate line, hundreds of fresh lanterns ignite on every upper balcony — and the Bastiodon wall halts and steps back.)
> Pull free and step into the gap!
  (You break free into the empty aisle. Behind the Bastiodon wall, red Synchro-Collar lamps shriek louder!)
  WARNING: Collar-overclocked Magnezone and Inteleon are locked onto the gap with Flash Cannon and Snipe Shot!
  [name: Courier] NOT YOU! Nyx ordered—!
  > Step back! -> (Rejoins safe branch: Bell Tower of Aurel tolls once and halts the wall!)
  > Stand between them and force the gap open!
    [name: Shield-Captain] Hold! That's the Unimprinted asset! Shields only — take them alive!
    BATTLE (may be lost): TrainerBattle.start(:MERIDIAN_DIRECTORATE, "Renn", :MERIDIAN_DIRECTORATE, "Bray")   # Lv 85–86
    (Win or lose: the unarmed lantern crowd surges behind you, crushing into the Bastiodon line!)
    [name: Shield-Captain] Hold! Second rank, cut collar-lock! HOLD—!
    (A rattled officer's Synchro-Collar spikes wild crimson on pure reflex — one blinding white flash of an overloaded beam — total black!)
    Script: Prismfall.game_over(:GO_INTO_THE_LINE)
    # Epitaph: "They didn't choose. The collar did. Meridian called it a tragic accident, and meant it."
V138 = 1.
```

---

## Map 423 — Moon Market: **Nyx, Odessa & Nadir Independence** (`V138 == 1 → 3`)
```
(Cavern-street of secret-brokers' stalls — half burned, the rest handing out clean gauze. Above the tiers, Odessa's Corviknight drops two crates of Skyreach bandages straight into Nyx's waiting arms!)
[portrait: ODESSA, smug] You're welcome, shadow-queen. Try not to invoice your own patients.
[portrait: NYX, deadpan] Three minutes late, Gale. Losing your nerve in the updrafts?
[portrait: ODESSA, neutral] Next crate's at dusk. Keep your neck whole till then, Nyx.
(Odessa vaults back onto her skiff-rope into the cavern rafters — hooking CB_ODESSA_NYX_2!)
(Nyx turns to you, soot on her silk sleeves and blood on her knuckles that isn't hers.)
[portrait: NYX, neutral] Sweetheart. You came down while everyone else fled up.
[name: Nyx] Carried bodies since midnight. Forty-one — including Corvin's clinic boy in Mirefen.
[portrait: NYX, angry] Underveil isn't on Accord maps. That's always been our charm.
[name: Nyx] Turns out it's also why nobody comes when they turn collared squads loose on us.
[portrait: NYX, neutral] This afternoon we do something gloriously stupid. Stay and watch.
V138 = 2.
```
- **Sidequest & EventMon Hooks (`420–423`):**
  - **`CB_ODESSA_NYX_2`:** Coordinate a covert medicine drop between Odessa's storm-skiff and Nyx's Moon Market runners — razor-sharp exes trading insults while quietly risking their lives for each other!
  - **`ZE_LETTERS_DOWN` Delivery:** Deliver Cogsworth's five commuter letters; the green door stands empty (*"She marched to the barricade with a frying pan — she's fine!"*).
  - **`NA_MOON_MARKET_DOGS`** & **`NA_GUTTER_DEBTS`** (Mother Gutter spar `Lv 85`).
  - **`SQ_ZARA_UNDERVEIL`:** Optional cameo encounter in Underveil's lower lantern alley.
  - **Gift EventMon:** Burned-stall vendor gifts **Morpeko "Market Day"** (`Lv 50`, Hunger Switch); **Glassfall Sliver #3** sold under a stall for one rumor.

### Moon Market Steps (`423`): **Declaration of Independence** (`V138 == 2 → 3`, `S149`)
```
(Every Sump Baron in Nadir stands bandaged behind Nyx before a cavern packed wall-to-wall with lifted lanterns.)
[portrait: NYX, neutral] Zenith calls us lawless. Fine — then we keep our own law.
[name: Nyx] From this hour, Nadir owes Zenith nothing. Not lifts, not slag, not Directorate!
[name: Nyx] We are the Undercity — and the Undercity is independent!
[portrait: NYX, smug] No crown will sign it. The Accord won't read it. We know.
[portrait: NYX, angry] Say it anyway!
(The entire cavern roars it back — louder than thunder!)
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

### Map 433 — Warden Nyx Calloway (`Dark`, Double Battle, Full 6-Mon · Cap `86`)
```
[portrait: NYX, smug] Everything has a price, sweetheart. Yours just climbed.
[portrait: NYX, neutral] Nothing on my floor is what it looks like. Neither am I — nor you.
[name: Nyx] Let's see which of us hides better in the dark.
BATTLE: Prismfall.gym_battle(pfm_gym(:LEADER_NYX), double: true)
# LOCKED Full 6-Mon Shadow-Broker Double Team (Cap 86) on :NEW_MOON:
# Weavile (83) + Honchkrow (83) · Grimmsnarl (84) + Umbreon (84)
# Tyranitar (85) + Ace: Zoroark (86 — Illusion doubles mind-games!)
```
- **Mid-battle (Zoroark's Illusion shatters):** `[bubble: NYX, smug, sparkle] Oh, look — the mask drops. It always does.`
```
(WIN:)
[portrait: NYX, neutral] Paid in full, sweetheart.
RECEIVE: UMBRA SEAL (Badge 16 — Unlocks Act V Player Level Cap 88!) & TM79 DARK PULSE.
V138 = 4.
```

---

## Nyx's Ledger Door (`423`): **Bargain & Family Sin** (`V138 == 4 → 5`)
```
[portrait: NYX, neutral] Business. I hold Meridian's wiring schematics for Crownhaven's new arena.
[name: Nyx] Every lock, every cable, every room beneath the stands.
[portrait: NYX, smug] My price is one secret — yours. The real one you'll learn tonight.
> Trade your secret for the arena schematics. (trade)
  Script: pf_choose(:ch17_nyx, :trade)   # sets NYX_BARGAIN_TAKEN (clean comm-cut in Ch21!)
  [portrait: NYX, happy] Lovely. I'll collect tonight. Take the oilcloth roll.
  RECEIVE: ARENA SCHEMATICS (Key Item).
> Refuse the bargain. (refuse)
  Script: pf_choose(:ch17_nyx, :refuse)
  [portrait: NYX, deadpan] Fine. Then I'll help sloppily at the worst moment and get myself hurt.
(As you turn to leave, Nyx speaks quietly to her carved crescent-moon door.)
[portrait: NYX, sad] House Calloway descended from Princess Maren's Royal Guard.
[name: Nyx] Three hundred years sworn to keep Drowned Aurelia's door secret.
[name: Nyx] Two years ago, I sold Aurelian Voss the way in.
[name: Nyx] Everything feels like "just a door" when you sell doors for a living.
V138 = 5.
```

### Optional Branch — **Map 838 Accord Archive** (`standing(:ACCORD) >= 4`, `V138 == 5 → 6`)
```
(Behind the Coastwatch cliff door on 821 sits a dry vault of oilskin cases. Brann Holloway waits at a reading desk.)
[portrait: BRANN, sad] Maren's original Secret Articles. The Tuning kills Sovereigns slowly.
[name: Brann] After AF 290 I reset the Crown's stone. Knew it was a splinter short. Never asked.
[name: Brann] Valen's arm is crystal to the shoulder. Weeks left. Take Maren's first Hymn page.
RECEIVE: MAREN'S HYMN PAGE (Key Item). V138 = 6.
```

---

## Maps 424, 824, 825 — **The Dive Into Drowned Aurelia** (`V138 >= 5 → 7`)
```
(Map 424 — Sump Docks. Captain Edda holds the tiller of a Gale Post dive barge while Sahar Ostrand checks brass helmet seals!)
[portrait: SAHAR, happy] Three hundred years! I've waited my whole life for this dive!
[portrait: EDDA, neutral] Rules: go down, come up. Tide tables don't wait for heroes.
[portrait: SAHAR, sad] And don't touch ANYTHING gold down there. Gilder gold *wants* things.
V138 = 7.
```
- **Drowned Spires (`824`, `:UNDERWATER` Dive):** Submerged golden terraces and defaced statues of King Aurelius. Free ancient static **Relicanth "Old Gilder"** (`Lv 78`, Rock Head). Optional cameo **`SQ_AMARIA_TITANIA` ("Deliverer")** opens in the lower flooded hall after Gym 16 (Double Battle `Lv 88`, Lapras "Deliverer" & Aegislash). Optional side-area **Ironbloom (`828`, `:BLEED`)** holds flowering rust, Scientist Rennick (`Lv 84`), and **Glassfall Sliver #5**.
- **Critical Guardian (`824` Terrace Gate — Past-Cap `Lv 86–87`!):**
  ```
  (A colossal Gilder-forged GOLURK awakens across the vault arch!)
  [portrait: SAHAR, shocked] Three hundred years underwater — and nobody ever told it to stand down!
  WARNING: PAST-CAP GUARDIAN! Terrace Warden fields Lv 86–87 Gilder Constructs (Player Cap: 86)!
  BATTLE: TrainerBattle.start(:GILDER_AUTOMATON, "Terrace Warden")
  # Bronzong 86, Klinklang 86, Gholdengo 86, Golurk 87 on :UNDERWATER.
  ```
- **Air Halls (`825`, `:CAVE`):** Dry vaulted chambers; the unlocked **Calloway Door** scratched with a crescent moon; static **Klefki "Doorkeeper"** (`Lv 78`, Prankster).

---

## Map 826 — **THE SUN COURT OF DROWNED AURELIA** *(ACT IV CLIMAX — STRICT NO-JOKES ZONE! `V138 == 7 → 10`)*
```
(A vast dry dome of gold, lapis, and 18 dark Plate-lamps ringing an ancient throne. Sahar illuminates six blazing murals: The Blight; The Two Weathers [red titan & blue titan under Aurelius]; The Gilded Chain binding an eighteen-hued god; The Calling; The God Breaking Itself as Aurelia sinks; and Princess Maren pulling one colorless splinter from the shattered golden hand!)
(Center floor rises an open, door-sized golden hand — the KEYSTONE CRADLE — its fingertips sheared off.)
(As you step forward, your chest scar ignites blazing colorless light straight through your coat! One by one, ALL EIGHTEEN PLATE-LAMPS ignite around the Sun Court in a rising eighteen-note chord!)
(Footsteps gasp on the Calloway stair behind you — soaking wet in a borrowed dive suit stands Nyx!)
[portrait: NYX, shocked] Oh...
[portrait: NYX, sad] Oh, darling. You're the missing piece.
(Sahar drops to her knees beside the cradle inscription, voice shaking.)
[portrait: SAHAR, neutral] "Here rests the One that is every color and none."
[portrait: SAHAR, sad] The Legend Plate. Arceus's heart. You carry the splinter torn from this hand!
\pf[PLAYER,neutral] ...I know. I think I always knew. I just didn't have the word.
Switch S148 CH17_SHARD_NAMED = ON. V138 = 8.
```
- **Game Over `GO_THE_THRONE` ("The Throne"):** Approaching the Gilded King's throne behind the cradle prompts Sahar's plea (*"Don't touch anything gold!"*) + `WARNING: The armrests' golden fingers are twitching.` Sitting anyway closes the golden hands over your wrists as the Sun Court seals: `Prismfall.game_over(:GO_THE_THRONE)` *(Epitaph: "You fit perfectly. That was the problem the Gilders were trying to solve.")*.

### **Aurelian Voss & Project NULL (`Silvally`) Unveiled** (`V138 == 8 → 9`)
```
(White plasma arcs carve open the far vault wall! A Meridian breach-bell docks cleanly into the air hall. Stepping through without armor or weapons comes Aurelian Voss — and pacing quietly at his heel walks a sleek, unmasked synthetic chimera whose blazing silver crest chimes through all eighteen hues of the Plate-lamps: PROJECT NULL — SILVALLY!)
[portrait: VOSS, happy] Oh, look at that. Ten years of telemetry — nothing compared to seeing it live.
(Silvally tilts its horned head toward your glowing chest; its RKS crest mirrors your colorless light softly.)
[portrait: VOSS, neutral] Meet Project NULL. Humanity's synthetic heart — built to mirror Multitype.
[name: Voss] A bridge so no living Sovereign ever turns to glass holding the Crown again.
[name: Voss] House Aurel. My bloodline. We changed our name and kept our notebooks.
[name: Voss] AF 290 was my resonance array. My dials. I didn't mean to crack the Crown —
[portrait: VOSS, sad] — yet I learned how to end three hundred years of bleeding.
(He taps his pocket — then points gently at the Meridian Badge Case resting at your hip.)
[portrait: VOSS, neutral] Every seal you earned mapped your shard's resonance straight to my Engine.
[name: Voss] You carried my key through eighteen doors. Sixteen down, two to go.
[name: Voss] Arceus dropped its broken Plates on our heads and never came back.
(He extends an open hand, palm up like the golden cradle.)
[portrait: VOSS, sad] Your mother wilted in exile because of a broken god.
[name: Voss] Stand with me at the Festival — let me fix the god.
```
**MAJOR CHOICE `:ch17_voss_offer`**
```
> Refuse his hand. (refuse)
  Script: pf_choose(:ch17_voss_offer, :refuse)
  [portrait: VOSS, neutral] You've only known five minutes. I've known twenty-five years.
  [name: Voss] I'll ask again when you've caught up.
> Feign agreement. (feign)
  Script: pf_choose(:ch17_voss_offer, :feign)   # sets VOSS_FEIGNED (weakens Silvally's opening sync in Ch21!)
  [portrait: VOSS, happy] I know you might be lying. Everyone lies at first. Come anyway.
> Accept — take his hand and mean it. (accept)
  Script: pf_choose(:ch17_voss_offer, :accept)   # sets VOSS_ACCEPTED (opens Concord Dawn!)
  [portrait: VOSS, sad] ...Thank you. Nobody has ever said yes before.
V138 = 9.
```

### **Rear-Guard Boss Clash — Kroll or Quent** *(Past-Cap `Lv 88–89` vs. Cap `86`! `V138 == 9 → 10`, `S147`)*
```
(Behind Voss, salvage winches haul the golden Keystone Cradle steadily toward the breach-bell!)
[portrait: VOSS, neutral] My associate will hold the door while we lift the cradle.
[if !KROLL_EXPOSED_CH13]
  [portrait: KROLL, smug] Still nobody believes you, kid. Even with tape!
  WARNING: PAST-CAP ADMIN CLASH! Sabine Kroll fields Lv 87–89 Pokémon (Player Cap: 86)!
  BATTLE: TrainerBattle.start(:MERIDIAN_KROLL, "Sabine", 1)
  # Full 6-Mon Team on :CAVE: Weavile 87, Drapion 87, Crobat 88, Zoroark 88, Kingambit 88, Mega Absol 89!
[else]
  [portrait: QUENT, happy] Your Legend resonance is astonishing! Hold still one second!
  WARNING: PAST-CAP ADMIN CLASH! Dr. Quent fields Lv 87–89 Pokémon (Player Cap: 86)!
  BATTLE: TrainerBattle.start(:MERIDIAN_QUENT, "Percival", 2)
  # Full 6-Mon Team on :CAVE: Electrode 87, Reuniclus 87, Klinklang 88, Magnezone 88, Rotom-Heat 88, Porygon-Z 89!
(WIN: Through the breach-hole, the golden hand vanishes into green water inside Voss's submersible.)
[portrait: VOSS, neutral] Win your last two badges. I'll see you at the coronation.
Switch S147 CH17_AURELIA_DONE = ON. V138 = 10.
```

---

## Maps 423 & 424 — **Ysolde's 41 Lanterns, Brann's Confession & "Thirty Days"** (`V138 == 10 → 13`)
```
(Map 423 — Moon Market steps at dusk. Forty-one warm Gravenmoor lanterns glow all the way up the stairs — one for every fallen resident of Nadir, including Wenlow. At the top stands Warden Ysolde lighting the last wick.)
[portrait: YSOLDE, neutral] Forty-one. One for each. The Hospice sent them down.
[portrait: YSOLDE, sad] ...Is Kestrel eating? You'd know better than I would.
(You shake your head gently. Ysolde nods as if that were an answer too.)
V138 = 11.

(Map 424 — Sump Docks at dawn. Sitting quietly on a mooring bollard with red eyes waits Brann Holloway.)
[if Archive branch done]
  [portrait: BRANN, sad] I knew it was your shard in the Archive before the cradle sang. Should've said.
[else]
  [portrait: BRANN, sad] Forgive an old coward, kid. The Tuning is real — the Crown kills Sovereigns.
  [name: Brann] When I reset the stone after AF 290, I knew a splinter was missing. Now I see it.
[portrait: BRANN, sad] Sovereign Valen's left arm is crystal clear to the shoulder. Weeks left.
[portrait: BRANN, neutral] His exact words: "Win your last two badges. Then come to me. I'll tell you all."
V138 = 12.

(Night settles over the Sump Docks. Nyx, Sahar in a wool blanket, Edda with her pipe, and [if ROWAN_ALIVE] Rowan gather on crates above black water where eighteen faint hues fade out far below.)
[portrait: NYX, neutral] Meridian wants you in that arena. The Accord wants you in that arena.
[name: Nyx] The Hollow wants you there. Two warring kings want you under their banner.
[portrait: NYX, sad] Thirty days, sweetheart. Every power in Velmora waits in one room.
[portrait: EDDA, neutral] Then we'd best make sure you walk in on your own two feet.
[anim: slow fade to black]
TITLE CARD: END OF ACT IV — THE DROWNED CROWN.
V138 = 13. Variable V101 STORY_ACT = 5. Variable V102 STORY_CHAPTER = 18.
CHAPTER CARD: Chapter 18, "The Hymn of Return" (ACT V · SOVEREIGN — Player Level Cap 88 unlocked!).
```

---

## Event, Sidequest & Roster Checklist (Chapter 17)
- **All 9 Sidequests (`16_SIDEQUESTS_AND_BONDS.md`) Hooked:** `NA_MOON_MARKET_DOGS` (`423`), `NA_GUTTER_DEBTS` (`423`), `AS_FORGE_REMEMBERS` (15+ Seals), `AS_OLD_CINDER` (Ashkaar), `AS_BRAZIER_WRIT` (Ashkaar), `OS_TYRANT_HEART` (Ossaria), `SQ_AMARIA_TITANIA` ("Deliverer" cameo, `824`), `SQ_ZARA_UNDERVEIL` (`420/423`), `CB_ODESSA_NYX_2` (`423`) + `ZE_LETTERS_DOWN` delivery (`420`).
- **Regular Trainers (17, Lv 81–85, Standard Mode):** `832` (2), `820` (3), `821` (3), `822` (2), `828` (1), Gym 16 (6).
- **Major / Boss Fights (Standard Story Mode, Full 6-Mon / Past-Cap):** Barricade Tag PC + Mother Gutter (`84–85`), Gym 16 Nyx Double (`83–86`, Cap `86`, Ace Zoroark), Terrace Warden Gilder-Automaton (`86–87`), Sun Court Admin Kroll or Quent (`87–89` vs Cap `86`), optional Amaria & Titania cameo (`88`).
