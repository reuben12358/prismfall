# Script: Chapter 18 — "The Hymn of Return" (The Lightless Deep & Pecharunt, Gloaming Duskwood, Gym 17 Celestine Aubade, The Hymn & Kestrel K7)

> **SUPERSEDED (2026-12-26).** This is the story before the December reboot: do not build, cite or review from it. The built story is `story/50` to `70_REBOOT_SCRIPT_*.md`; the story that ships is v8 (`CANON.md` section 3). See `CANON.md` at the repository root.

> **Levels and caps** in this script are from when it was written (the 12-07 reboot); the game's are in `design/LEVEL_CURVE.md` and `pbs/trainers.txt`.

> **Final playable script** for Chapter 18 (**Act V — Sovereign**, 2026-12-10 Story Buff-Up).
> **Maps:** The Blind Road out of Underveil (`852` The Throat, `840` The Blindwater, `844/845` The Lightless Deep, `848` Inverted Ward [optional], `850` Mothwell, `841` Gloamwood Verge), then **Gloaming Duskwood** (`440–455`: town `440`, lantern-moth market, Maelis's dusk-garden, dusk-chapels, Great Tree Roots `443`, Gym 17 `450–455`).
> **Player Level Cap:** **`88`** (beating Gym 17 Celestine Aubade awards the **Oath Seal** and unlocks **Cap `90`**!).
> **Past-Cap Law (Act V — Standard baseline; scales in Hard/Casual):** Every major trainer fields **6 Pokémon**. Key story clashes exceed your player cap (`88`): **Multi-Bar Boss `Pecharunt` (`Lv 90–91`, 3 Bars)** and **Kestrel `K7` (`Lv 88–90` / `90–92`)**!
> **100% Pokémon-World Soul:** Strictly Pokémon-native battles, Moves, Fields, Plates, and Pokédex lore throughout. Nadir's **Sweetrot** plague and Elowen's **Loyal Three** tie directly into **Pecharunt's Binding Mochi** Pokédex lore; Celestine's **Mimikyu** mirrors Velmora wearing Arceus's 18 Plates like a borrowed costume; **Sylveon's** soothing ribbons halt conflict; **Aegislash's** hilt-judgment stays physically visible throughout `K7`.
> **Order:** Follows `story/36_SCRIPT_CH17.md`. Chapter 19 (`38_SCRIPT_CH19.md`, *"Glass & Fire"*) follows.
> **Sources:** `08_ACT_V.md`, `03_CAST.md`, `09_MYSTERIES_FORESHADOWING.md`, `10_CHOICES_ENDINGS.md` (`:ch18_kestrel_ring`, `:war_legend`, `GO_FAIR_BARGAIN`, `GO_STAY_OUT`), `14_WAR_AND_BLESSING.md`, `15_COMEDY.md` (Ch18 `"Phrasing"`), `16_SIDEQUESTS_AND_BONDS.md` (`EL_ENCORE`, `EL_TWILIGHT_CLOISTER`, `IS_CAUSEWAY_MATRIARCH`, `NA_SWEETROT`, `AN_SHIV`, `PD_MIMIKYU_STAGE`, `CB_KESTREL_RING`), `design/CAMEOS.md` §7.

## Conventions
- **Zero Narration Boxes:** All action, movement, camera beats, and Pokémon cries live strictly in `[bracketed stage directions]`, never printed as prose narration boxes.
- **Portrait Cast (Multi-Expression `CAST`):** Celestine (true form: looks 20, is 61, barefoot), Kestrel, Juno, Corvin (if `CORVIN_FREED`), plus 1-portrait side cast: Mother Gutter (`GUTTER`), Queen Maelis (`MAELIS`), Prince Caedmon (`CAEDMON`), and cameo **Shiv** (`SHIV`, Desolation portrait).
- **Plain `[name: X]`:** Sweetrot Thralls, Thornguard Captain Rowe, Lantern-Moth Vendors, Army Deserters, Envoys (Hallgerd & Tavi), Gloaming Choir, route & gym trainers.
- **Pecharunt Boss:** `Prismfall::Bosses.wild_battle(:PECHARUNT_DEEP)` — Past-Cap `Lv 90–91`, 3 Bars (`:DARK_CRYSTAL → :NEW_MOON`), `:catch => false` (rematched & catchable in Cap 100 Post-Game!).
- **Gym 17 Call:** `Prismfall.gym_battle(17, double: true)` on `:FAIRY_TALE` — **Full 6-Mon Oath-Wood Double Team (`Cap 88`):** `Grimmsnarl (85)` + `Tinkaton (85)` · `Gardevoir (86)` + `Togekiss (86)` · `Mimikyu (87, Mimikium Z)` + **Ace: `Sylveon (88)`**.
- **Kestrel `K7` Call:** `Prismfall.rival_battle(:RIVAL_KESTREL, "Kestrel", 7, field: :FAIRY_TALE)` — Past-Cap `Lv 88–90` (`90–92` ace `Aegislash "Morwen"`!).
- **Ogerpon:** Walks beside the PC as an overworld follower if `OGERPON_TRUSTED` (joins the party only in Cap 100 Post-Game `PG_OGERPON`).
- **Counter `V139` (`CH18_STEP`):** `0` The Throat · `1` Lightless Deep First Thrall · `2` Pecharunt Freed (`S150`) · `3` Gloamwood Verge Celestine · `4` Gloaming Arrival · `5` War Envoys (`:war_legend`) · `6` Gym 17 Won (`Oath Seal`, Cap `90`) · `7` Complete Hymn of Return (`S151`) · `8` K7 & Ring (`S152`) · `9` South Gate Close (`V102 = 19`).
- **State Set Here:** `S150 CH18_PECHARUNT_DONE`, `S151 CH18_HYMN_GOT`, `S152 CH18_K7_DONE`, `V114 KESTREL_STAGE = 4`. Keys: `:war_legend`, `:ch18_kestrel_ring`. Game Overs: `GO_FAIR_BARGAIN`, `GO_STAY_OUT`. Key Items: `THE HYMN OF RETURN` (complete), `ROYAL WRIT` (optional, Maelis).
- **Strict No-Jokes Zones:** Inside the Lightless Deep (`V139 0 → 2`) and from the Hymn of Return (`V139 6 → 7`) through chapter close! `"Phrasing"` plays cleanly at Gloaming's bakery (`V139 4–5`).

---

# CHAPTER 18 — "The Hymn of Return"

**Chapter start:** `V101 = 5`, `V102 = 18`, `V139 = 0`.
`CHAPTER CARD: Chapter 18, "The Hymn of Return".`
**Quest Log ("Eighteen Roads"):** *Two seals left: Gloaming Duskwood (Gym 17), then Wyrmrest (Gym 18). Corvin traced Sweetrot down beneath Underveil.*

---

## Map 852 — Moon Market Steps & The Throat's Gate (`V139 == 0`)
*(STRICT NO-JOKES ZONE through Pecharunt!)*
```
[if CORVIN_FREED]
  [At the Throat's black sinkhole gate stands Dr. Corvin Mott with an oil-lamp and three glass sample jars, plague half-mask strapped back into place. Sticking half an inch out of his coat pocket sits Wenlow's dented bandage tin — pf_wenlow_tin. Sitting close beside Corvin's boots, eyes soft and stubborn, waits Wenlow's bruised Chansey.]
  [portrait: CORVIN, neutral] Ah. Good morning, \PN. Don't look at me like a grieving relative — I came down from Cragholm on the first morning lift.
  [name: Corvin] Bastion's old seams smell like chalk, and frankly my lungs prefer a proper subterranean hazard.
  [Chansey nudges Corvin's shin gently; Corvin reaches down to smooth one torn ribbon around its ear without looking away from the dark stair.]
  [portrait: CORVIN, neutral] Sweetrot. Twenty years I've dosed Nadir's fever-wards for it, blamed Sump Barons' cheap sugar-vats, and billed nobody.
  [name: Corvin] Turned out I was wrong on all counts. It doesn't come from the Barons. It leaks up from beneath them — down the Throat.
  [portrait: CORVIN, sad] Wenlow worked it out two weeks ago from the Quiet Ward intake margins.
  [name: Corvin] Misspelled "neurotoxin" three different ways on a single page, drew a little smiling peach in the corner, and still beat a forty-one-year-old apothecary to the etiology by twenty years.
  [name: Corvin] I told him I'd read his notebook on Sunday. I didn't open it until —
  [His gloved fingers brush the rim of Wenlow's dented bandage tin in his pocket. For one heartbeat his shoulders dip; then his clinical posture snaps cleanly back.]
  [portrait: CORVIN, neutral] I read it. Every illegible margin. And since my clinic is short one very loud apprentice today...
  [portrait: CORVIN, sad] Let's finish his rounds, \PN. I'll mind the mouth of the shaft with Chansey while you clear whatever's singing at the bottom.
[else]
  [A weathered medical satchel rests atop the Throat's iron gate beside Wenlow's dented bandage tin. Pinned to the strap is a clumsy, cheerful note with three ink-blots: "Dr. C — Sweetrot ISN'T from the Barons! Look at the spore-count! It comes from UNDER. Down the Throat! — W."]
  [Pinned underneath in a Hollow runner's neat block letters: "Found on the Mirefen Infirmary desk beside an untouched tea tray. Thought you should see it."]
```

## Maps 852 & 840 — The Throat (`:NEW_MOON`) & The Blindwater (`:CAVE`)
- **The Throat (`852`):** A pitch-black sinkhole stair below the drained Sump. On the echo-ledge, a hollow chime answers footsteps one beat late — hiding **Glassfall Sliver #1**. 2 trainers (`Lv 82–83`: Punk Sallow-the-Younger, Hex Maniac Morwenna).
- **The Blindwater (`840`):** A black underground lake traversed by Surf; on its dry center island waits **Glassfall Sliver #2**. 3 trainers (`Lv 83–84`: Fisher Blind Tam, Ruin Maniac Pell-the-Younger, Black Belt Master Oyuki: *"I trained without sight for ten winters. Learned one thing: I miss sight."*).
  - `[name: Sump Miner] Smell that hanging off the water? Warm peaches. You don't smell orchard peaches six hundred feet under slag. Keep your sleeves over your nose, kid.`

---

## Maps 844/845 — The Lightless Deep (`:DARK_CRYSTAL`): **The First Thrall** (`V139 == 0 → 1`)
```
[A warm, breathless cavern of glowing violet-pink crystal, thick with an impossibly sweet scent of ripe summer peaches. Rows of glistening, peach-shaped mochi-pods hang on pale vines across the stone floor. Dozens of missing Nadir citizens tend the vines with battered watering cans — every single one humming softly with the exact same wide, vacant smile.]
[Among them, waxed coat hem soaked in pink sap, patting soil around a glowing root with horrifying tenderness, kneels ancient Sump Baron Mother Gutter. Her Muk lies curled asleep in the corner, grinning weakly.]
[portrait: GUTTER, neutral] Oh — hello, topsider. You brought your little lamp down. Isn't it quiet here?
[name: Mother Gutter] No bells. No lifts. No one shouting about taxes or forty-one sheets on the stairs.
[name: Mother Gutter] I come down every night after the market closes. Have done for — oh, let me think —
[name: Mother Gutter] — longer than the Barons. Longer than the Sump. Longer than Zenith had neon.
[portrait: GUTTER, sad] I was the first one it asked, you know. Just a girl hiding from the cliff-fall with nothing left to eat.
[name: Mother Gutter] It gave me one sweet bite, and suddenly nobody had to be hungry or lonely again.
[name: Mother Gutter] It only wanted company, ferry-kid. Down in the dark, we all only wanted company.
[Deeper inside the violet crystal cluster, a small round peach-colored shell crowned with glistening violet chains rotates smoothly toward you. Two bright eyes snap wide in a joyful, hollow grin — pulsing sweet pink mist straight toward your lungs!]
[Your foreign Starter springs cleanly in front of your knees, barking sharply as your colorless Legend scar flares — burning the sweet scent clean out of the air around you both!]
[portrait: GUTTER, shocked] Oh... oh no, little shell — they can't taste it! Don't get angry, please—!
V139 = 1.
```

### **Past-Cap Boss: Pecharunt** (`V139 == 1 → 2`, `S150` — Key Event 1)
```
WARNING: PAST-CAP MYTHICAL BOSS! Pecharunt fields Lv 90–91 power across 3 Bars (Player Cap: 88)!
BATTLE: Prismfall::Bosses.wild_battle(:PECHARUNT_DEEP)
# Lv 90–91, 3 Bars, :DARK_CRYSTAL → :NEW_MOON at Bar 2; :catch => false (rematch in Cap 100 Post-Game!).
# Bar 2 Break: "The violet crystals gutter out one by one! Binding Mochi chains snap!"
# Bar 3 Break: "'Mochi, mochi...' The sweet chant falters in the dark!"
# Defeat: "Across the Deep, the violet chains shatter — and the thralls finally stop smiling!"
[LOSE: Whiteout to Underveil's Center; Pecharunt restarts at Bar 1.]
```
```
[SFX: Glass chains snapping like dry stalks! The glowing violet tethers burst into pale sparks across the cavern. The empty peach shell clatters twice down a narrow crystal fissure and vanishes into the dark. The pink glow dies completely.]
[One by one, tin watering cans slip from trembling hands and clang onto wet stone. Quiet, ragged crying rises through the dark — the awful, honest sound of waking from a three-day dream into a real week.]
[Mother Gutter drops back onto the damp flagstones, her iron-bound ledger falling open across her knees. Under your plain lantern light, without the pink veil, she looks impossibly, fragilely old.]
[portrait: GUTTER, sad] ...Three hundred and eleven years. Look at the first page — it's written right here in my own girlhood hand.
[name: Mother Gutter] AF negative eleven. Before the sky fell. I wrote down every date, every flood, every Baron's name... and I never once read it back.
[She lifts one thin, spotted hand toward you, a shaky, defiant spark returning to her voice.]
[portrait: GUTTER, neutral] Well? Don't stand there staring at an old ghost, topsider — haul me up!
[name: Mother Gutter] I've got an independent Market to run, and forty-one families who need bread instead of sugar-dreams.
[name: Mother Gutter] For however many mornings I've got left now.
Switch S150 CH18_PECHARUNT_DONE = ON. V139 = 2.
```
- **The Old Story Turns Over (Crystal Wall Mural, inspect after `S150`):**
  ```
  [Scratched deep into the darkened crystal wall behind the dead vines: a chained peach shell holding three leashed beasts — Okidogi, Munkidori, and Fezandipiti — marching west toward Elowen's woods. Beside it, the three beasts flee in terror from a tiny masked figure lifting a mossy ivy cudgel.]
  [if OGERPON_TRUSTED]
    [Waiting silently at the Lightless Deep's stone arch, Ogerpon tilts its teal mask up at the scratched mural for a long, still heartbeat. A soft, fierce hum rumbles behind its wood-carved smile — three centuries of Elowen's slander answered in stone.]
    [Ogerpon steps lightly beside your foreign Starter, taps its cudgel twice against your ankle, and trots south toward Gloamwood looking back to make sure you follow.]
    # Ogerpon joins as overworld follower (S223) all the way to Gloaming's gate!
  ```
- **Sidequest & Hangout Hooks (`16_SIDEQUESTS_AND_BONDS.md`):**
  - **`NA_SWEETROT`:** Opens immediately after `S150` as the Sweet Market wakes in Underveil (reward: **Poltchageist**, `Lv 78`!).
  - **Hangout (`V139 >= 2`):** **Corvin** at the Deep's mouth (`CORVIN_FREED`) tending waking thralls beside Wenlow's Chansey while keeping `pf_wenlow_tin` close; or **Mother Gutter** on the Moon Market steps reading three centuries of Nadir back aloud.
  - **`IS_CAUSEWAY_MATRIARCH`:** Also open now if revisiting Isenmar's coastal causeway (`16_SIDEQUESTS_AND_BONDS.md`).

---

## Maps 848 & 850 — Inverted Ward (`:INVERSE`, Optional) & Mothwell
- **Inverted Ward (`848`):** An abandoned Prism Choir hospital turned upside down by the thinning Glass — iron beds hanging from the ceiling, lamps burning downward.
  - `[name: Choir Nurse Echo] Cantor Ines, bed nine. Throat-strain. She'll sing again by autumn. They always tell the quiet ones they'll sing again.`
  - **Glassfall Sliver #3** on the inverted ceiling-floor. 2 trainers (`Lv 83–84`: Sister Ama, Psychic Ottilie).
- **Mothwell (`850`):** A lantern-moth hamlet emerging into Elowen's duskwood. At the glowing spring waits static **Morelull "Lamp"** (`Lv 83`, Effect Spore) beside **Glassfall Sliver #4**. 2 trainers (`Lv 83–84`: Lantern-Boy Fen, Lass Posy).

---

## Map 841 — Gloamwood Verge: **"By Royal Order"** (`V139 == 2 → 3`)
```
[Eternal violet dusk spills west across Elowen's border oaks. Crisp Meridian survey ribbons flutter from every third bough. Across the mossy road stands Prince Caedmon's Thornguard behind a braided wall of living briar.]
[name: Thornguard Captain] Halt right there! By Prince Caedmon's Forest Compact, Gloamwood is closed under Meridian charter!
[name: Thornguard Captain] Sixteen seals or twenty — no Festival challengers pass this hedge! Turn back before my squad makes you!
BATTLE: TrainerBattle.start(:THORNGUARD, "Captain Rowe")
# Single Battle on :FAIRY_TALE (Lv 84–85: Chesnaught 84, Gallade 84, Tsareena 85, Trevenant 85, Rillaboom 85).
[WIN: Captain Rowe catches his breath, lifting a silver whistle to his lips.]
[name: Thornguard Captain] Stubborn kid! Fine — second squad, close the briars and hold the—
[SFX: Soft chime of moth-bells! Out of the violet mist behind the hedge glides a barefoot woman in moth-wing grey, twilight blossoms threaded through loose silver-blonde hair. She looks twenty; her dark eyes hold sixty-one calm winters. Where her bare ankles pass, the knotted thorns uncoil flat like tall summer grass.]
[portrait: CELESTINE, neutral] Captain Rowe.
[name: Celestine] Bar this child's step tonight, and the wood will mispronounce your name to your grandchildren.
[Every knight freezes dead still. Everyone born under Elowen's canopy knows Gloaming's Warden cannot tell a single lie. Captain Rowe drops his brass whistle as if it burned him; the living briar-wall parts wide.]
[portrait: CELESTINE, happy] Ah — look who wandered back under my eaves. You were terribly rude about my turnip soup last winter, you know.
[name: Celestine] And entirely honest, which is why I liked you. It really was dreadful soup.
[portrait: CELESTINE, neutral] Come along, little walker of the eighteen roads. Step light on the roots.
[name: Celestine] Remember Gloaming's single courtesy: always ask the price before your tongue says yes.
[portrait: CELESTINE, smug] Always, darling. Even when the voice asking sounds as sweet as mine.
V139 = 3.
```
- 2 trainers on the Verge (`Lv 84–85`: Thornguard Ilsabet, Meridian Surveyor Gant).

---

## Map 440 — Gloaming Duskwood (`:FAIRY_TALE`, `V139 == 3 → 5`)
Elowen's oldest town, grown inside living twilight beneath lantern-moths the size of palms.

### Town Beats, Deserters & Sidequests (`16_SIDEQUESTS_AND_BONDS.md`)
- **Army Deserters (100% Pokémon-Native!):** Runaways from both war fronts sheltering in the one town where nobody can lie to them:
  - `[name: Isenmar Glacier-Scout] I walked off the sledges because my Lapras started weeping when the dune-sand froze red. You ever hear a Lapras cry? Nobody fights after that.`
  - `[name: Ashkaar Dragon-Rider] My Flygon banked straight away from a refugee tent when the officer blew the charge-horn. I figured I wasn't braver than my own dragon.`
- **Gift EventMon — Hatenna "Hush"** (`Lv 55`, Magic Bounce), from an Ashkaar rider: *"She feels every ounce of rage inside half a mile. At Siege Camp she screamed nonstop until her little ribbon wilted. Please — take her somewhere quiet."*
- **Sidequest Hooks (`16_SIDEQUESTS_AND_BONDS.md`):**
  - **`EL_TWILIGHT_CLOISTER`:** Restore Gloaming's three dusk-chime shrines before the lantern-moths scatter.
  - **`EL_ENCORE`:** Opens in Saltmere Playhouse — Dorian's pre-Festival rehearsal check-in!
  - **`PD_MIMIKYU_STAGE` *(Pokédex Lore Quest)*:** Behind the dusk-chapel waits a shy wild **Mimikyu** patching a torn yellow rag (*Pokédex: wears a borrowed costume hoping to be loved*); bringing it a ribbon from Tamsin's scrap-pack earns a **Spell Tag** and unlocks Celestine's quiet reflection on Velmora wearing Arceus's 18 Plates like a borrowed rag!
  - **`AN_SHIV` ("Dreamwalker" Cameo):** Unlocks in the dusk-chapels right after Gym 17 (see below!).

### Bakery Corner Booth — **Comedy Scene Ch18: `"Phrasing"`** (`15_COMEDY.md` §4, `V139 4–5`)
```
[Inside the warm twilight bakery, Juno bounces nervously behind a tray of slightly lopsided violet pastries — furious since dawn over her cousin Prince Caedmon's Compact — while Tsareena "Sweetpea" delicately pokes a crumb off the edge. Across the booth sits Kestrel, Meridian skiff docked outside, black coat pulled tight around his shoulders, staring grimly into a mug and muttering under his breath.]
[portrait: KESTREL, neutral] Not in here, \PN. Don't start. Meet me at the Great Tree roots after you finish Celestine's hall.
[portrait: JUNO, happy] Oh, ignore Mr. Thundercloud — I baked dusk-honey cakes to apologize for Caedmon being an absolute thorned turnip! Lady Celestine, please tell me you like them!
[portrait: CELESTINE, neutral] ...
[portrait: CELESTINE, happy] I have never tasted anything remotely like them.
[name: Celestine] I will remember them for the rest of my life.
[portrait: KESTREL, deadpan] [emote: sweat] She can't lie.
[portrait: CELESTINE, smug] I cannot lie. I can, however, phrase.
[portrait: JUNO, crying] KESTREL, are they terrible?! Tell me the truth right now — I used twice the clover honey!
[portrait: KESTREL, panic] Why are you yelling at ME?! I ate FOUR!
[portrait: JUNO, angry] Wait — you ate four?! They WERE good! ...Wait, or are you just starving?!
[portrait: KESTREL, deadpan] Both can be true, Hale. Finish your gym, \PN. At the roots.
```
- **Hangout (`V139 4–8`):** Juno at the bakery (*Dusk-Honey Cakes*); Celestine in the dusk-chapel.

### Optional — **Queen Maelis** (Dusk-Garden under polite Thornguard watch)
```
[Inside a walled twilight garden, eighty-two-year-old Queen Maelis clips dead stems off a pale dusk-rose that has neither bloomed nor wilted in forty years. Two nervous Thornguard stand three paces back, pretending not to eavesdrop.]
[portrait: MAELIS, neutral] My son Caedmon thinks Elowen's oldest forest is a timber balance-sheet he can trade to Aurelian Voss for paved roads.
[name: Maelis] Sixty years I have worn the Evergreen Crown, child, and I learned one rule in my first month: the wood is sovereign.
[portrait: MAELIS, smug] I am merely the old gardener it tolerates because I remember to water the borders.
[name: Maelis] Take this wax-sealed writ. It opens the Wardguard's Sovereign Ascent straight up to Crownhaven's main gate.
[portrait: MAELIS, neutral] When I disown Caedmon's Compact in front of the Festival next week, I want every crown in Velmora to know which side Elowen chose — and why.
RECEIVE: ROYAL WRIT (Key Item).
```

### ☠ **`GO_FAIR_BARGAIN` ("Fair Bargain")** (Lantern-Moth Market)
```
[A quiet wooden stall stacked with glass jars glowing faintly with captive lantern-moths. The vendor never blinks, smiling softly beneath a woven hood.]
[name: Moth Vendor] Something rare for the colorless walker? Fresh from the twilight eaves.
[name: Moth Vendor] How about the true answer to your mother's final question?
[SFX: Faint distant hum of a silver Choir tuning-fork — echoing Ines's letter from the Prologue: "Did I do right by you?"]
> Buy it.
  [name: Moth Vendor] Oh, lovely. No need to trouble yourself asking the price. You'll pay nicely either way.
  > Take the jar.
    Script: Prismfall.game_over(:GO_FAIR_BARGAIN)
    # Epitaph: "The price was your name. You are very happy now, as a lantern-moth."
  > Ask the price first.
    [name: Moth Vendor] Oh, dear — you've been taking tea with Celestine, haven't you?
    [name: Moth Vendor] Your name, sweetheart. Just your name — easy to carry, lighter without it. ...No? Pity.
> Ask what it costs.
  [name: Moth Vendor] Your name, sweetheart. Just your name. ...No? Then walk on, clever thing.
> Walk on.
```

### Chapel Steps — **The Two War Envoys (`CHOICE :war_legend`, `V139 == 4 → 5`)**
```
[On opposite sides of the dusk-chapel stair wait Hallgerd, a frost-bearded skald of Isenmar with a carved horn at his belt, and Tavi, an Ashkaar Ember-Captain in scorched dragonhide. Under Gloaming's twilight canopy, neither can wrap their war in noble slogans.]
[name: Hallgerd] Unimprinted. Thane Eirik sends word — and because this cursed wood won't let me pretty it up, here it is plain:
[name: Hallgerd] Isenmar is out of salt, out of coal, and out of winter. Kyogre sleeps restless in the Ice Vault beneath Lake Rime.
[name: Hallgerd] Calm the sea-titan to answer our horns east across Ossaria, and this war ends in one cold morning.
[name: Tavi] Dominar Hrothgar sends me for the mirror of that plea — and I can't dress it in poetry here either.
[name: Tavi] Our riders are bleeding out on wet sand. Reshiram waits inside Wyrmscar Rift.
[name: Tavi] Speak the oath early to wake its white fire, and boil the northern sea off our border before another squadron drowns.
[name: Hallgerd] You know the old coastal rhyme, Ashkaar. Wake one titan on the dunes, and its opposite answers from the horizon.
[name: Tavi] I know the rhyme by heart, skald. And my cousin died on the Rimed Sands Tuesday. I asked anyway.
```
```
> Calm Kyogre for Isenmar. (calm_kyogre)
  Script: pf_choose(:war_legend, :calm_kyogre)
  [name: Hallgerd] ...Then the sea rides east — as gently as an angry ocean can be steered.
  [name: Tavi] And the white dragon will answer from the crags. Remember I told you without lying.
> Wake Reshiram for Ashkaar. (wake_reshiram)
  Script: pf_choose(:war_legend, :wake_reshiram)
  [name: Tavi] Then white fire flies west by dawn.
  [name: Hallgerd] And the deep tide rises to meet it. You called both when you named one.
> Neither. (neither)
  Script: pf_choose(:war_legend, :neither)
  \pf[PLAYER,neutral] I'm not turning two living legends loose on soldiers who just want to go home.
  [name: Hallgerd] ...Then we settle it on the sand with our own teams and our own blood.
  [name: Tavi] Most honest thing anybody has said on these steps all week. Walk safe, kid.
V139 = 5.
```

---

## Maps 450–455 — **GYM 17: Celestine Aubade** (`Fairy`, `:FAIRY_TALE` Double Battle · Cap `88`)
Storybook Gym puzzle (`450` Prologue Page → `451` Red Path → `452` Midnight Ballroom → `453` Eight Princesses gauntlet → `454` Warden Arena → `455` optional Ninth Door Mastery). Gym trainers (10): Eight Princesses + Lady + Beauty (`Lv 83–86`).

### Map 454 — **Warden Arena (`V139 == 5 → 6`)**
```
[A clearing beneath interwoven glowing boughs where lantern-moths trace slow gilded rings in the air. Celestine stands barefoot at the mossy center, Sylveon's pale ribbons trailing warmly across her wrist while a tiny yellow-cloaked Mimikyu peeks shyly from behind her hem.]
[portrait: CELESTINE, neutral] "Once upon a time" — that is the only hour Gloaming's clock has ever kept.
[portrait: CELESTINE, happy] Listen closely, little walker. My chapel singers hummed over a shard of Glassfall for a whole turning of the moon — three hundred dusks without a single sunrise —
[name: Celestine] — until the stone learned my shy little ghost's heartbeat by name.
[Mimikyu hops forward half a step, patting its lopsided painted cheeks proudly.]
[portrait: CELESTINE, smug] Every good fairy tale holds one true creature hiding inside a borrowed rag so the world won't flinch when it looks closely.
[portrait: CELESTINE, sad] Velmora wears eighteen divine Plates the exact same way, darling. My Mimikyu wears yellow cloth.
[portrait: CELESTINE, happy] Come dance, then — let us see whether your heart keeps time when the music turns real!
BATTLE: Prismfall.gym_battle(17, double: true)
# Full 6-Mon Oath-Wood Double Team on :FAIRY_TALE (Cap 88 — LOCKED):
#   Lead: Grimmsnarl (85) + Tinkaton (85)
#   Mid:  Gardevoir (86) + Togekiss (86)
#   Back: Mimikyu (87, Mimikium Z — Let's Snuggle Forever!) + Ace: Sylveon (88, soothing ribbons!)
```
- **Mimikium Z Activation (`Let's Snuggle Forever`):** `[bubble: CELESTINE, happy, sparkle] "This is the verse where it hugs you! Hold still — it's far worse if you run!"`
- **Sylveon Send-Out:** `[bubble: CELESTINE, neutral] "Sylveon's ribbons hush every angry pulse in the clearing. Show me yours still beats true."`
- **Win:**
```
[Sylveon bows gracefully, ribbons unwinding soft rose light across the moss; Mimikyu pats your Starter's paw once before darting happily back behind Celestine's skirt.]
[portrait: CELESTINE, happy] "And they lived." Full stop. That is the whole sentence, darling.
[name: Celestine] Not "happily," not "forever" — just lived. It's a kinder ending than most kings ever bother to write.
[portrait: CELESTINE, neutral] Take the Oath Seal. Seventeen down — one dragon gate left. Come down to the Great Tree's roots now; the singers have been waiting forty years to finish their song.
RECEIVE: OATH SEAL (Badge 17 — Player Level Cap raised to 90!).
RECEIVE: TM21 DAZZLING GLEAM.
V139 = 6.
```

---

## Map 443 — Great Tree Roots: **The Hymn of Return** (`V139 == 6 → 7`, `S151` — Key Event 2A)
*(STRICT NO-JOKES ZONE begins here through chapter close!)*
```
[A hushed dusk-chapel grown inside the cathedral ribs of the Great Tree's living roots. Thirty Gloaming singers stand beneath drifting lantern-moths, bare-footed children standing in the front row. Hidden inside the root-knot behind the altar gleams Glassfall Sliver #5.]
[portrait: CELESTINE, neutral] Look at them, \PN. Three generations learned these words in whispers so Crownhaven's Hierophants wouldn't snip them out of the prayer-books.
[name: Celestine] I have waited forty years — since the afternoon Princess Maren's last living chorister put my hand on this root — for someone colorless to walk under these eaves.
[portrait: CELESTINE, happy] Listen closely, little walker. They never sing the final verse for anyone else.
[Celestine lifts two fingers. Clear, unhurried, and luminous, thirty voices rise together — the suppressed Hymn of Return, complete at last:]
```
> *Eighteen we borrowed, eighteen we keep / till the wounded land has learned to sleep;*
> *then one of no color, the eighteen roads walked, / shall carry them home, as the old ones talked —*
> *not chained, not broken, not bought, not crowned: / given back, as a gift is found.*
```
[if has MAREN'S HYMN PAGE || HOLLOW_SANCTUARY_OPEN]
  [Inside your Bag, Brann's yellowed Archive page — or Brother Wick's hurried Choir verse — warms softly against your hip. Beneath the cut margin, ink long thought faded darkens cleanly into view: "given back, as a gift is found."]
[Silence settles gently over the roots. Even the lantern-moths pause mid-air.]
[portrait: CELESTINE, neutral] Hear the difference a single noun makes, darling?
[name: Celestine] Sovereign Valen reads "one of no color" as vessel — a fresh jar to pour his dying pain into.
[name: Celestine] Aurelian Voss reads it as key — a brass tooth milled to finish his ancestor's engine.
[name: Celestine] The Hollow read it as hammer — an iron wedge to smash the sky open.
[portrait: CELESTINE, sad] None of them stopped to read what Maren actually wrote. It says *walker*.
[name: Celestine] Someone who walked all eighteen roads, met the ordinary people living underneath every Plate, and still chose to open their hand.
[portrait: CELESTINE, smug] I cannot lie, \PN. I can, however, sing.
[portrait: CELESTINE, neutral] Carry the Plates home, walker.
RECEIVE: THE HYMN OF RETURN (Key Item — Complete).
Switch S151 CH18_HYMN_GOT = ON. V139 = 7.
```

---

## Map 443 — Outside the Roots: **Kestrel `K7`, Morwen's Ring & `GO_STAY_OUT`** (`V139 == 7 → 8`, `S152` — Key Event 2B)
```
[Outside the Great Tree's twilight archway stands Kestrel Vane. His white Meridian sponsor jacket hangs half-unbuttoned over his mother's black coat and eighteen gleaming seals; Voss's brass Resonance Gauntlet hums nervously along his left forearm. In his bare right fist, Aegislash's Poké Ball shakes.]
[He isn't wearing his sneer. He isn't trying to sound sharp or cutting. Under the moth-light, sixteen-year-old Kestrel looks utterly terrified.]
[portrait: KESTREL, angry] Stop walking! Don't take one more step down that trail!
[name: Kestrel] I put it all together, \PN! Every rotten memo Voss left unlocked on his desk, every lie Valen stamped "confidential" in AF 290!
[portrait: KESTREL, panic] Voss wants a living battery to wire into his golden machine! Valen wants a fresh prison guard to turn into crystal piece by piece!
[name: Kestrel] Even the Hollow just want to swing you like a crowbar at the sky and pray you don't shatter first!
[portrait: KESTREL, crying] Don't you get it?! Not ONE of them cares whether you walk out of Crownhaven breathing!
[name: Kestrel] Everyone who loved you died keeping you safe — Morwen threw her name and her life on that floor for you, Ines wilted across the sea for you, even Corvin's loud little clinic kid stepped in front of a beam for you —
[portrait: KESTREL, angry] — NOT YOU TOO!
[Kestrel's voice cracks wide open across the twilight clearing. He drags his forearm across his eyes, jaw clenched so hard it shakes, and steps directly into your path.]
[portrait: KESTREL, sad] Stay out of Crownhaven. Just this once, let ME be the reckless idiot!
[name: Kestrel] I have all eighteen badges too! Let me walk onto that Festival floor, beat Valen in front of forty thousand people, and force him to speak my mother's name while you're safe on Edda's ferry!
[portrait: KESTREL, neutral] Every fairy tale in this stupid forest has a knight and a dragon. I spent ten months sharpening myself into the knight.
[He releases AEGISLASH ("Morwen") with a sharp snap of his wrist. The royal ghost-blade materializes in twilight gold — yet the instant Kestrel lifts his Meridian-gauntleted hand toward its grip, Aegislash's blue cloth sash FLINCHES backward two inches! Its single eye darts anxiously between Kestrel's shaking face and your chest, blade chiming a low, protesting note as it refuses his gloved hand!]
[portrait: KESTREL, angry] ...Don't start with me right now, Morwen! I'm trying to keep them ALIVE!
[He raises his bare hand, pointing straight at your chest — knuckles trembling.]
[name: Kestrel] If I have to break your team right here in the moss so you miss the Crownhaven draw — then fine! Hate me forever! At least you'll be alive to hate me!
WARNING: PAST-CAP RIVAL CLASH! Kestrel K7 fields Lv 88–92 Pokémon (Player Cap: 90)!
BATTLE: Prismfall.rival_battle(:RIVAL_KESTREL, "Kestrel", 7, field: :FAIRY_TALE)
# Full 6-Mon Team (Lv 88–92): Staraptor (88), Scizor (89), Houndoom/Gyarados (89), Mismagius (90), Starter-Evo (90), Ace: Aegislash "Morwen" (92)!
# Flinch Hook (bond(:KESTREL) >= 3 on Aegislash entry): Aegislash's sash pulls taut away from the buzzing Gauntlet; Kestrel hesitates 1 turn!
#   [bubble: KESTREL, sad] "...Stop looking at me like she did. Both of you."
# Ace Bark: "Knights are supposed to win! That's the whole deal!"
[LOSE: Rival rule — story continues; Aegislash lowers its shield gently between you both as Kestrel whispers hoarsely: "Please. Just once, stay down."]
```

### **`CB_KESTREL_RING` (`CHOICE :ch18_kestrel_ring`, if PC carries `MORWEN'S RING`)**
```
[Silence floods back into the roots. Kestrel recalls his exhausted team slowly — lingering one extra second on Aegislash, which drifts close to nudge his bare shoulder softly before entering its Ball. Kestrel slumps heavily onto a mossy root with his elbows on his knees, staring at the dirt.]
[portrait: KESTREL, sad] ...Couldn't even stop you here. What kind of knight can't even win when it actually matters?
> Press Morwen's Keystone Ring into his hand now. (give_now)
  Script: pf_choose(:ch18_kestrel_ring, :give_now)   # KESTREL +3, YSOLDE +2; unlocks Mega Scizor in K8!
  [You step across the moss, open his clenched right hand gently, and lay a band of dark silver and colorless glass across his palm — the exact match to your own Keystone.]
  \pf[PLAYER,neutral] Edda kept it ten years on the Dovetail. Said to give it back the day you wouldn't throw it away.
  [Kestrel stares down at his mother's ring as if the moss just opened underneath him. His breath catches.]
  [portrait: KESTREL, shocked] ...That's hers. The bevel on the silver — I used to twist it on her finger when I couldn't sleep.
  [portrait: KESTREL, sad] Why would you hand this to me right after I tried to knock you out of the Festival?
  \pf[PLAYER,neutral] Because I don't want a knight fighting for me, Kestrel. I want my friend walking in beside me.
  [His throat works silently. Slowly, carefully, he slides Morwen's Ring onto his bare right finger. It fits without a hair of slack. He turns his palm up in the twilight — the colorless Keystone stays completely quiet, not singing yet, waiting for the day he throws away the other metal on his arm.]
  [portrait: KESTREL, neutral] ...It didn't light up. Course not. Not while I'm still wearing Voss's collar on my other wrist.
> Keep it until Crownhaven. (keep)
  Script: pf_choose(:ch18_kestrel_ring, :keep)
  [Your fingers tighten quietly around the ring inside your pocket. Not here in the dark. Not while he's still trying to run ahead alone.]
```

### ☠ **`GO_STAY_OUT` ("Somebody Else's Story")**
```
[Kestrel pushes himself upright off the root, wiping the dust from his mother's black coat. His eyes meet yours — exhausted, stripped of every sharp defense.]
[portrait: KESTREL, neutral] Last time I'll ask like a decent human being, \PN.
[name: Kestrel] Go back to Ferrow's Landing. Let me go to Crownhaven alone. Stay out of it?
> Yes. I'll stay out.
  [portrait: KESTREL, sad] ...Okay. Thank you.
  [name: Kestrel] First time since Tidewatch you ever actually listened to me. Don't look back.
  [He turns his back and walks away into the violet dusk, carrying the Gauntlet and the weight of eighteen Plates alone.]
  Script: Prismfall.game_over(:GO_STAY_OUT)
  # Epitaph: "You did what everyone told you since the ferry. Voss's Engine took Kestrel instead."
> No. I'm coming.
  \pf[PLAYER,neutral] No. I'm coming to Crownhaven, Kestrel. And nobody else is dying in my place.
  [portrait: KESTREL, angry] Don't come! I mean it — you stubborn, impossible—
  [He stops mid-shout, letting out a long, shaking sigh that turns almost into a tired half-laugh.]
  [portrait: KESTREL, neutral] ...Fine. You never listen. Never did when we were five, either.
  [portrait: KESTREL, smug] Then hear me, \PN: beat Sigrun, keep your neck intact on those dunes, and don't you dare lose before you reach my half of the bracket!
  [name: Kestrel] See you under the lights.
Switch S152 CH18_K7_DONE = ON. Variable V114 KESTREL_STAGE = 4. V139 = 8.
```

---

## Optional Cameo — **`AN_SHIV`: "Dreamwalker"** (`design/CAMEOS.md` §7, Dusk-Chapels after Gym 17)
- Desolation's **Shiv** (`FESTIVAL_SHIV`, v1, `Lv 88`, Ace: high-HP **Ambipom**) slips through Gloaming's endless twilight: *"Met you already. Standing on a ferry, glowing like a lighthouse."*
- Complete three brief dream-errands (return a lost name, finish a dead man's sentence, guide a child's Pokémon out of a stray dream), then battle Shiv (`Prismfall.cameo_battle(:FESTIVAL_SHIV, "Shiv", 1)`).
- Reward: **Dusk Stone** + **Dream Mist** (Key Item: replay completed interludes) + `S187 = ON` (Post-Game Lv 100 rematch unlocked!).

---

## Chapter Close — Gloaming South Gate (`V139 == 8 → 9`)
```
[Gloaming's mossy south arch, where permanent dusk thins toward crisp morning blue. Far overhead, Kestrel's white skiff banks sharply north over the canopy toward Crownhaven's spires.]
[if OGERPON_TRUSTED]
  [Ogerpon sits down neatly beside the boundary stones, looking southwest toward the red volcanic smoke of dragon country. It bows its green wooden mask once to you, touches paws lightly with your foreign Starter, and trots quietly back beneath the Great Tree to keep watch beside Juno.]
[Celestine stops two bare paces shy of the sunlit line, toes curled cleanly inside the twilight shade.]
[portrait: CELESTINE, neutral] One seal left between you and the caldera, little walker. Sigrun Ashfall's.
[portrait: CELESTINE, smug] The only Warden in Velmora harder to hold a polite conversation with than me — though she hits people with dragons instead of phrasing.
[portrait: CELESTINE, sad] I cannot walk past these stones with you, darling.
[name: Celestine] Beneath the Pixie Plate's eaves, time sits gentle on my skin. Step one inch into ordinary sunlight, and I am sixty-one, stiff-kneed, and very, very tired.
[portrait: CELESTINE, happy] Walk well across the sand, \PN. Keep the song tucked warm in your pocket — and I'll meet you under Crownhaven's lamps to sing it loud enough for heaven to hear.
V139 = 9. Variable V102 STORY_CHAPTER = 19.
CHAPTER CARD: Chapter 19, "Glass & Fire".
QUEST LOG: "Eighteen Roads" — Cross the Thornwar Marches to Wyrmrest Citadel (Gym 18).
```

---

## Event, Sidequest & Roster Checklist (Chapter 18)
- **All 7 Sidequests (`16_SIDEQUESTS_AND_BONDS.md`) Hooked:** `NA_SWEETROT` (Poltchageist reward, `844`), `EL_TWILIGHT_CLOISTER` (`440`), `EL_ENCORE` (Saltmere), `IS_CAUSEWAY_MATRIARCH` (Isenmar revisit), `AN_SHIV` ("Dreamwalker" cameo, `440/443`), `PD_MIMIKYU_STAGE` (`440`), `CB_KESTREL_RING` (`443`).
- **Glassfall Slivers (5):** `852` echo-ledge · `840` dry island · `848` inverted ceiling-floor · `850` Mothwell lantern-pool · `443` Great Tree root-knot.
- **EventMons (3):** **Poltchageist** (`NA_SWEETROT`, `Lv 78`), **Hatenna "Hush"** (`Lv 55`, Magic Bounce, gift in `440`), **Morelull "Lamp"** (`Lv 83`, Effect Spore, static in `850`).
- **Trainers (21, Lv 82–86, Standard baseline):** `852` (2), `840` (3), `848` (2), `850` (2), `841` (2), Gym 17 (10: Eight Princesses + Lady + Beauty).
- **Major / Boss Fights (Cap `88 → 90`):** Past-Cap **Pecharunt** (`Lv 90–91`, 3 Bars), Thornguard **Captain Rowe** (`Lv 84–85`), **Gym 17 Celestine Aubade** (`Lv 85–88` Double, Full 6-Mon, Oath Seal → Cap `90`), Past-Cap **Kestrel `K7`** (`Lv 88–92`, Full 6-Mon), optional **Shiv** (`Lv 88`).
