# Script: Chapter 18 — "The Hymn of Return" (The Lightless Deep & Pecharunt, Gloaming Duskwood, Gym 17 Celestine Aubade, The Hymn & Kestrel K7)

> **Final playable script** for Chapter 18 (**Act V — Sovereign**, 2026-12-07 Story Reboot).
> **Maps:** The Blind Road out of Underveil (`852` The Throat, `840` The Blindwater, `844/845` The Lightless Deep, `848` Inverted Ward [optional], `850` Mothwell, `841` Gloamwood Verge), then **Gloaming Duskwood** (`440–455`: town `440`, lantern-moth market, Maelis's dusk-garden, dusk-chapels, Great Tree Roots `443`, Gym 17 `450–455`).
> **Player Level Cap:** **`88`** (beating Gym 17 Celestine Aubade awards the **Oath Seal** and unlocks **Cap `90`**!).
> **Past-Cap Law (Act V — Standard Story Mode ONLY):** Every major trainer fields **6 Pokémon**. Key story clashes exceed your player cap (`88`): **Multi-Bar Boss `Pecharunt` (`Lv 90–91`, 3 Bars)** and **Kestrel `K7` (`Lv 88–90` / `90–92`)**!
> **100% Pokémon-World Soul:** Strictly Pokémon-native battles, Moves, Fields, Plates, and Pokédex lore throughout. Nadir's **Sweetrot** plague and Elowen's **Loyal Three** tie directly into **Pecharunt's Binding Mochi** Pokédex lore; Celestine's **Mimikyu** mirrors Velmora wearing Arceus's 18 Plates like a borrowed costume; **Sylveon's** soothing ribbons halt conflict.
> **Order:** Follows `story/36_SCRIPT_CH17.md`. Chapter 19 (`38_SCRIPT_CH19.md`, *"Glass & Fire"*) follows.
> **Sources:** `08_ACT_V.md`, `03_CAST.md`, `09_MYSTERIES_FORESHADOWING.md`, `10_CHOICES_ENDINGS.md` (`:ch18_kestrel_ring`, `:war_legend`, `GO_FAIR_BARGAIN`, `GO_STAY_OUT`), `14_WAR_AND_BLESSING.md`, `15_COMEDY.md` (Ch18 `"Phrasing"`), `16_SIDEQUESTS_AND_BONDS.md` (`EL_ENCORE`, `EL_TWILIGHT_CLOISTER`, `IS_CAUSEWAY_MATRIARCH`, `NA_SWEETROT`, `AN_SHIV`, `PD_MIMIKYU_STAGE`, `CB_KESTREL_RING`), `design/CAMEOS.md` §7.

## Conventions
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
  (At the Throat's sinkhole gate stands Dr. Corvin Mott with a lamp and sample jars, mask back on. Peeking half an inch from his coat pocket sits Wenlow's dented bandage tin — pf_wenlow_tin.)
  [portrait: CORVIN, neutral] I came down from Cragholm on the first lift.
  [name: Corvin] I wasn't staying topside. Not today.
  [name: Corvin] Sweetrot. Twenty years I've treated it. Today I traced it.
  [name: Corvin] It doesn't come from the Sump Barons. It comes from under them.
  [portrait: CORVIN, sad] Wenlow worked it out first, from the Quiet Ward notes.
  [name: Corvin] I didn't read them until —
  (His gloved fingers brush the dented bandage tin in his pocket. He steadies.)
  [portrait: CORVIN, neutral] I read them. Let's finish his rounds.
[else]
  (A satchel rests on the Throat's gate beside Wenlow's dented bandage tin. Pinned to it is a clumsy, cheerful note: "Dr. C — Sweetrot ISN'T from the Barons! It comes from UNDER. Down the Throat! — W.")
  (Underneath, in a Hollow runner's hand: "Found on the Infirmary desk. Thought you should see.")
```

## Maps 852 & 840 — The Throat (`:NEW_MOON`) & The Blindwater (`:CAVE`)
- **The Throat (`852`):** A pitch-black sinkhole stair below the drained Sump. On the echo-ledge, a hollow chime answers footsteps one beat late — hiding **Glassfall Sliver #1**. 2 trainers (`Lv 82–83`: Punk Sallow-the-Younger, Hex Maniac Morwenna).
- **The Blindwater (`840`):** A black underground lake traversed by Surf; on its dry center island waits **Glassfall Sliver #2**. 3 trainers (`Lv 83–84`: Fisher Blind Tam, Ruin Maniac Pell-the-Younger, Black Belt Master Oyuki: *"I trained without sight. Learned one thing: I miss sight."*).
  - `[name: Sump Miner] Smell that? Peaches. You don't smell peaches down here. Not natural.`

---

## Maps 844/845 — The Lightless Deep (`:DARK_CRYSTAL`): **The First Thrall** (`V139 == 0 → 1`)
```
(A warm cavern of glowing violet-pink crystal, thick with sweet peach scent. Rows of glistening peach-shaped mochi-pods grow on vines across the cavern floor. Dozens of Nadir folk tend them with watering cans — every single one smiling blankly.)
(Among them, waxed coat hem wet, tending a glowing vine with terrifying gentleness, kneels Mother Gutter.)
[portrait: GUTTER, neutral] Oh, it's you, topsider. Isn't it lovely down here?
[name: Mother Gutter] I come down every night. Have done for —
[name: Mother Gutter] — longer than the Barons. Longer than the Sump.
[name: Mother Gutter] I was the first one it asked.
[name: Mother Gutter] It only wanted company. We all only wanted company.
(Deeper in the crystal, a small round peach-colored shell crowned with violet chains turns slowly toward you. It grins — drawing out every hidden craving in the cavern.)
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
(LOSE: Whiteout to Underveil's Center; Pecharunt restarts at Bar 1.)
```
```
(The violet chains snap apart in a shower of pale sparks. The empty peach shell clatters into a deep crystal crevice and vanishes down into the dark. The pink glow dies.)
(One by one, watering cans hit the stone. Quiet crying rises through the cavern — the sound of waking from a sweet dream into a real week.)
(Mother Gutter sits back on the cave floor, her ledger open across her lap. Under your lamp she looks impossibly, fragilely old.)
[portrait: GUTTER, neutral] ...Three hundred and eleven years. It says so right here.
[name: Mother Gutter] I wrote down every date. I never read it back.
[name: Mother Gutter] Help me up, topsider. I've got a Market to run.
[name: Mother Gutter] For however long that is now.
Switch S150 CH18_PECHARUNT_DONE = ON. V139 = 2.
```
- **The Old Story Turns Over (Crystal Wall Mural, inspect after `S150`):**
  ```
  (Scratched deep into the ancient crystal wall: a chained peach shell holding three leashed beasts — Okidogi, Munkidori, Fezandipiti — marching toward Elowen's woods. Then the three beasts fleeing back from a small masked figure wielding a club.)
  [if OGERPON_TRUSTED]
    (Waiting silently at the Deep's mouth, Ogerpon gazes at the scratched mural for a long heartbeat. Then it turns south toward Gloaming and looks back to see if you're following.)
    # Ogerpon joins as overworld follower (S223) all the way to Gloaming's gate!
  ```
- **Sidequest & Hangout Hooks (`16_SIDEQUESTS_AND_BONDS.md`):**
  - **`NA_SWEETROT`:** Opens immediately after `S150` as the Sweet Market wakes in Underveil (reward: **Poltchageist**, `Lv 78`!).
  - **Hangout (`V139 >= 2`):** **Corvin** at the Deep's mouth (`CORVIN_FREED`) tending waking thralls while keeping Wenlow's tin close; or **Mother Gutter** on the Moon Market steps reading three centuries of Nadir back aloud.
  - **`IS_CAUSEWAY_MATRIARCH`:** Also open now if revisiting Isenmar's coastal causeway (`16_SIDEQUESTS_AND_BONDS.md`).

---

## Maps 848 & 850 — Inverted Ward (`:INVERSE`, Optional) & Mothwell
- **Inverted Ward (`848`):** An abandoned Prism Choir hospital turned upside down by the thinning Glass — iron beds hanging from the ceiling, lamps burning downward.
  - `[name: Choir Nurse Echo] Cantor Ines, bed nine. Throat. She'll sing again. They always say that.`
  - **Glassfall Sliver #3** on the inverted ceiling-floor. 2 trainers (`Lv 83–84`: Sister Ama, Psychic Ottilie).
- **Mothwell (`850`):** A lantern-moth hamlet emerging into Elowen's duskwood. At the glowing spring waits static **Morelull "Lamp"** (`Lv 83`, Effect Spore) beside **Glassfall Sliver #4**. 2 trainers (`Lv 83–84`: Lantern-Boy Fen, Lass Posy).

---

## Map 841 — Gloamwood Verge: **"By Royal Order"** (`V139 == 2 → 3`)
```
(Eternal dusk spills west across Elowen's border. Meridian survey flags flutter on every third oak. Ahead, Prince Caedmon's Thornguard blocks the road behind a woven wall of living briar.)
[name: Thornguard Captain] Halt! By Prince Caedmon's Forest Compact, Gloamwood is closed!
[name: Thornguard Captain] No Festival challengers pass. Turn back before I make you!
BATTLE: TrainerBattle.start(:THORNGUARD, "Captain Rowe")
# Single Battle on :FAIRY_TALE (Lv 84–85: Chesnaught 84, Gallade 84, Tsareena 85, Trevenant 85, Rillaboom 85).
(WIN:)
[name: Thornguard Captain] (blowing his brass whistle) Fine! Second squad — form line!
(From the violet dusk behind the briars walks a barefoot woman in moth-wing grey, crowned in pale dusk-blossoms. She looks twenty; her eyes are sixty-one. The woven thorn parts like tall grass around her ankles.)
[portrait: CELESTINE, neutral] Captain.
[name: Celestine] Stop this child, and the wood will remember your name wrong forever.
(Every knight freezes. Everyone in Elowen knows Gloaming's Warden cannot tell a lie. Captain Rowe lowers his hand; the thorn wall unweaves itself flat.)
[portrait: CELESTINE, happy] We've met before. You were terribly rude about my soup.
[name: Celestine] You were right — it was awful. Come along, little walker.
[portrait: CELESTINE, neutral] One rule in Gloaming: always ask the price before saying yes.
[name: Celestine] Always. Even with me.
V139 = 3.
```
- 2 trainers on the Verge (`Lv 84–85`: Thornguard Ilsabet, Meridian Surveyor Gant).

---

## Map 440 — Gloaming Duskwood (`:FAIRY_TALE`, `V139 == 3 → 5`)
Elowen's oldest town, grown inside living twilight beneath lantern-moths the size of palms.

### Town Beats, Deserters & Sidequests (`16_SIDEQUESTS_AND_BONDS.md`)
- **Army Deserters (100% Pokémon-Native!):** Runaways from both war fronts sheltering in the one town where nobody can lie to them:
  - `[name: Isenmar Glacier-Scout] I ran because my Lapras cried when the sand froze red.`
  - `[name: Ashkaar Dragon-Rider] My Flygon wouldn't dive on kids. I'm not braver than it.`
- **Gift EventMon — Hatenna "Hush"** (`Lv 55`, Magic Bounce), from an Ashkaar rider: *"She feels everyone's rage. At camp she screamed nonstop. Take her somewhere quiet."*
- **Sidequest Hooks (`16_SIDEQUESTS_AND_BONDS.md`):**
  - **`EL_TWILIGHT_CLOISTER`:** Restore Gloaming's three dusk-chime shrines before the lantern-moths scatter.
  - **`EL_ENCORE`:** Opens in Saltmere Playhouse — Dorian's pre-Festival rehearsal check-in!
  - **`PD_MIMIKYU_STAGE` *(Pokédex Lore Quest)*:** Behind the dusk-chapel waits a shy wild **Mimikyu** patching a torn yellow rag (*Pokédex: wears a borrowed costume hoping to be loved*); bringing it a ribbon from Tamsin's scrap-pack earns a **Spell Tag** and unlocks Celestine's quiet reflection on Velmora wearing Arceus's 18 Plates like a borrowed rag!
  - **`AN_SHIV` ("Dreamwalker" Cameo):** Unlocks in the dusk-chapels right after Gym 17 (see below!).

### Bakery Corner Booth — **Comedy Scene Ch18: `"Phrasing"`** (`15_COMEDY.md` §4, `V139 4–5`)
*(Juno came south furious at her cousin Caedmon's Compact; Kestrel's Directorate skiff docked at dawn — he sits eating silently, muttering only: "Not here. At the roots. After.")*
```
[portrait: JUNO, happy] I baked dusk-honey cakes! Lady Celestine, do you like them?
[portrait: CELESTINE, neutral] ...
[portrait: CELESTINE, happy] I have never tasted anything remotely like them.
[name: Celestine] I will remember them for the rest of my life.
[portrait: KESTREL, deadpan] [emote: sweat] She can't lie.
[portrait: CELESTINE, smug] I cannot lie. I can, however, phrase.
[portrait: JUNO, crying] KESTREL, are they terrible?!
[portrait: KESTREL, panic] Why are you yelling at ME?! I ate FOUR!
```
- **Hangout (`V139 4–8`):** Juno at the bakery (*Dusk-Honey Cakes*); Celestine in the dusk-chapel.

### Optional — **Queen Maelis** (Dusk-Garden under polite Thornguard watch)
```
(Queen Maelis prunes a twilight rose that has neither bloomed nor wilted in forty years.)
[portrait: MAELIS, neutral] My son thinks Elowen's forest is a ledger entry.
[name: Maelis] Sixty years on the throne, and I know better. The wood is sovereign.
[name: Maelis] I am merely the gardener it tolerates.
[name: Maelis] Take this writ. It opens the Wardguard's Sovereign Ascent to Crownhaven.
[name: Maelis] When I disown Caedmon's Compact, everyone will know which side I chose.
RECEIVE: ROYAL WRIT (Key Item).
```

### ☠ **`GO_FAIR_BARGAIN` ("Fair Bargain")** (Lantern-Moth Market)
```
(A stall of glass jars glowing with captive lantern-moths. The vendor never blinks.)
[name: Moth Vendor] Something special for the colorless walker?
[name: Moth Vendor] The true answer to your mother's last question.
(Ines's letter from the Prologue — the line you've read a hundred times: "Did I do right by you?")
> Buy it.
  [name: Moth Vendor] Lovely. No need to ask the price. You'll pay either way.
  > Take the jar.
    Script: Prismfall.game_over(:GO_FAIR_BARGAIN)
    # Epitaph: "The price was your name. You are very happy now, as a lantern-moth."
  > Ask the price first.
    [name: Moth Vendor] Oh, you've been talking to Celestine.
    [name: Moth Vendor] Your name, sweetheart. Just your name. ...No? Pity.
> Ask what it costs.
  [name: Moth Vendor] Your name, sweetheart. Just your name. ...No? Then walk on.
> Walk on.
```

### Chapel Steps — **The Two War Envoys (`CHOICE :war_legend`, `V139 == 4 → 5`)**
```
(On opposite ends of the dusk-chapel stair wait Hallgerd, a fur-clad skald of Isenmar, and Tavi, an Ashkaar Ember-Captain in dragonhide. Neither can lie here.)
[name: Hallgerd] Unimprinted. Thane Eirik asks.
[name: Hallgerd] Kyogre sleeps in the Ice Vault beneath Lake Rime.
[name: Hallgerd] Calm it to follow our horns east, and this war ends in one morning.
[name: Tavi] Dominar Hrothgar asks. Reshiram sleeps inside Wyrmscar Rift.
[name: Tavi] Speak the oath early to wake its flame, and drive the sea off our sand.
[name: Hallgerd] A legend on the dunes wakes its opposite. You know the old song.
[name: Tavi] I know the song. I asked anyway.
```
```
> Calm Kyogre for Isenmar. (calm_kyogre)
  Script: pf_choose(:war_legend, :calm_kyogre)
  [name: Hallgerd] Then the sea comes east, as gently as a sea can.
  [name: Tavi] And the white dragon will answer it. Remember I told you.
> Wake Reshiram for Ashkaar. (wake_reshiram)
  Script: pf_choose(:war_legend, :wake_reshiram)
  [name: Tavi] Then white fire rides west.
  [name: Hallgerd] And the sea will answer. You called both by naming one.
> Neither. (neither)
  Script: pf_choose(:war_legend, :neither)
  [name: Hallgerd] ...Then we settle it with our own teams.
  [name: Tavi] Most honest thing anyone's said on these steps all week.
V139 = 5.
```

---

## Maps 450–455 — **GYM 17: Celestine Aubade** (`Fairy`, `:FAIRY_TALE` Double Battle · Cap `88`)
Storybook Gym puzzle (`450` Prologue Page → `451` Red Path → `452` Midnight Ballroom → `453` Eight Princesses gauntlet → `454` Warden Arena → `455` optional Ninth Door Mastery). Gym trainers (10): Eight Princesses + Lady + Beauty (`Lv 83–86`).

### Map 454 — **Warden Arena (`V139 == 5 → 6`)**
```
[portrait: CELESTINE, neutral] Once upon a time — the only time Gloaming keeps.
[portrait: CELESTINE, happy] My chapels sang over a crystal sliver for a year of dusks.
[name: Celestine] Until it knew my little ghost by heart.
[portrait: CELESTINE, smug] Every story needs one true thing wearing a borrowed costume.
[name: Celestine] Velmora wears eighteen Plates. My Mimikyu wears yellow.
BATTLE: Prismfall.gym_battle(17, double: true)
# Full 6-Mon Oath-Wood Double Team on :FAIRY_TALE (Cap 88 — LOCKED):
#   Lead: Grimmsnarl (85) + Tinkaton (85)
#   Mid:  Gardevoir (86) + Togekiss (86)
#   Back: Mimikyu (87, Mimikium Z — Let's Snuggle Forever!) + Ace: Sylveon (88, soothing ribbons!)
```
- **Mimikium Z Activation (`Let's Snuggle Forever`):** `[bubble: CELESTINE, happy, sparkle] "This is the part where it hugs you. Hold still — it's worse if you run."`
- **Sylveon Send-Out:** `[bubble: CELESTINE, neutral] "Sylveon's ribbons calm fighting hearts. Show me yours still beats true."`
- **Win:**
```
[portrait: CELESTINE, happy] And they lived. That is the end of the sentence.
[name: Celestine] It's a kinder ending than most kingdoms write.
RECEIVE: OATH SEAL (Badge 17 — Player Level Cap raised to 90!).
RECEIVE: TM21 DAZZLING GLEAM.
V139 = 6.
```

---

## Map 443 — Great Tree Roots: **The Hymn of Return** (`V139 == 6 → 7`, `S151` — Key Event 2A)
*(STRICT NO-JOKES ZONE begins here through chapter close!)*
```
(A dusk-chapel grown inside the Great Tree's roots. Thirty Gloaming singers stand beneath lantern-moths, children in front. Hidden in the root-knot behind the altar gleams Glassfall Sliver #5.)
[portrait: CELESTINE, neutral] I've waited forty years for you, little colorless thing.
[name: Celestine] Listen. They don't sing the whole song for anyone else.
(The choir lifts its voice — the suppressed Hymn of Return, complete at last:)
```
> *Eighteen we borrowed, eighteen we keep / till the wounded land has learned to sleep;*
> *then one of no color, the eighteen roads walked, / shall carry them home, as the old ones talked —*
> *not chained, not broken, not bought, not crowned: / given back, as a gift is found.*
```
[if has MAREN'S HYMN PAGE || HOLLOW_SANCTUARY_OPEN]
  (In your Bag, Brann's old page — or Wick's hurried verse — warms gently. The missing final line darkens into view: "given back, as a gift is found.")
[portrait: CELESTINE, neutral] Valen reads "one of no color" as vessel.
[name: Celestine] Voss reads it as key. The Hollow read it as hammer.
[name: Celestine] It says walker.
[portrait: CELESTINE, smug] I cannot lie. I can, however, sing.
[name: Celestine] Carry the Plates home, walker.
RECEIVE: THE HYMN OF RETURN (Key Item — Complete).
Switch S151 CH18_HYMN_GOT = ON. V139 = 7.
```

---

## Map 443 — Outside the Roots: **Kestrel `K7`, Morwen's Ring & `GO_STAY_OUT`** (`V139 == 7 → 8`, `S152` — Key Event 2B)
```
(Under the Great Tree's dusk-lit roots stands Kestrel. His white Meridian sponsor jacket hangs open over eighteen gleaming badges; Aegislash's Poké Ball shakes in his fist. He isn't angry — he's terrified for you.)
[portrait: KESTREL, angry] I figured it out! Every piece of it!
[name: Kestrel] Voss wants a battery! Valen wants a prison guard!
[name: Kestrel] The Hollow want a crowbar to smash the sky open!
[portrait: KESTREL, sad] Stay out of Crownhaven — let ME win the Festival and end it!
[name: Kestrel] I'll beat Valen in front of everyone and force him to say her name!
[portrait: KESTREL, neutral] Every fairy tale has a knight and a dragon. I'm the knight.
(He aims the Poké Ball straight at your chest.)
[name: Kestrel] Guess what that makes you.
WARNING: PAST-CAP RIVAL CLASH! Kestrel K7 fields Lv 88–92 Pokémon (Player Cap: 90)!
BATTLE: Prismfall.rival_battle(:RIVAL_KESTREL, "Kestrel", 7, field: :FAIRY_TALE)
# Full 6-Mon Team (Lv 88–92): Staraptor (88), Scizor (89), Houndoom/Gyarados (89), Mismagius (90), Starter-Evo (90), Ace: Aegislash "Morwen" (92)!
# Flinch Hook (bond(:KESTREL) >= 3 on Aegislash entry): Kestrel hesitates 1 turn!
#   [bubble: KESTREL, sad] "...Stop looking at me like she did."
# Ace Bark: "Knights are supposed to win. That's the whole deal!"
(LOSE: Rival rule — story continues; Kestrel whispers: "Please. Just once, stay down.")
```

### **`CB_KESTREL_RING` (`CHOICE :ch18_kestrel_ring`, if PC carries `MORWEN'S RING`)**
```
(Kestrel slumps onto a mossy root with his back turned, Poké Balls recalled.)
> Press Morwen's Keystone Ring into his hand now. (give_now)
  Script: pf_choose(:ch18_kestrel_ring, :give_now)   # KESTREL +3, YSOLDE +2; unlocks Mega Scizor in K8!
  (You lay black glass and silver in his palm — the same colorless stone as yours.)
  \pf[PLAYER,neutral] Edda kept it ten years. Said give it when you won't throw it away.
  (He stares at it for a long quiet breath. He slides it onto his finger. It fits.)
  (He turns his hand over. The keystone stays quiet — not singing yet.)
> Keep it until Crownhaven. (keep)
  Script: pf_choose(:ch18_kestrel_ring, :keep)
  (Your fingers close around the ring in your pocket. Not here. Not yet.)
```

### ☠ **`GO_STAY_OUT` ("Somebody Else's Story")**
```
[portrait: KESTREL, neutral] (standing) Last chance. Stay out of Crownhaven?
> Yes. I'll stay out.
  [portrait: KESTREL, sad] ...Okay. Thank you. You finally listened.
  (He walks away into the dusk. You let him carry the Crown alone.)
  Script: Prismfall.game_over(:GO_STAY_OUT)
  # Epitaph: "You did what everyone told you since the ferry. Voss's Engine took Kestrel instead."
> No. I'm coming.
  [portrait: KESTREL, angry] Don't come. I mean it.
  [portrait: KESTREL, neutral] (a shaking sigh) ...Fine. You never listen.
  [name: Kestrel] Then don't lose before you reach me in that arena.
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
(Gloaming's south gate, where eternal dusk thins toward morning. Far overhead, Kestrel's white skiff banks north toward Crownhaven.)
[if OGERPON_TRUSTED]
  (Ogerpon sits down neatly at the gate stones. It looks south-west toward dragon country, bows its green mask once to you, and trots back beneath the Great Tree.)
[portrait: CELESTINE, neutral] One seal left, little walker. Sigrun Ashfall's.
[name: Celestine] Only Warden in Velmora harder to talk to than me.
[name: Celestine] I can't walk past this line. Gloaming is the only place I stay young.
[name: Celestine] Everywhere else, I am sixty-one and tired. Walk well.
V139 = 9. Variable V102 STORY_CHAPTER = 19.
CHAPTER CARD: Chapter 19, "Glass & Fire".
QUEST LOG: "Eighteen Roads" — Cross the Thornwar Marches to Wyrmrest Citadel (Gym 18).
```

---

## Event, Sidequest & Roster Checklist (Chapter 18)
- **All 7 Sidequests (`16_SIDEQUESTS_AND_BONDS.md`) Hooked:** `NA_SWEETROT` (Poltchageist reward, `844`), `EL_TWILIGHT_CLOISTER` (`440`), `EL_ENCORE` (Saltmere), `IS_CAUSEWAY_MATRIARCH` (Isenmar revisit), `AN_SHIV` ("Dreamwalker" cameo, `440/443`), `PD_MIMIKYU_STAGE` (`440`), `CB_KESTREL_RING` (`443`).
- **Glassfall Slivers (5):** `852` echo-ledge · `840` dry island · `848` inverted ceiling-floor · `850` Mothwell lantern-pool · `443` Great Tree root-knot.
- **EventMons (3):** **Poltchageist** (`NA_SWEETROT`, `Lv 78`), **Hatenna "Hush"** (`Lv 55`, Magic Bounce, gift in `440`), **Morelull "Lamp"** (`Lv 83`, Effect Spore, static in `850`).
- **Trainers (21, Lv 82–86, Standard Mode):** `852` (2), `840` (3), `848` (2), `850` (2), `841` (2), Gym 17 (10: Eight Princesses + Lady + Beauty).
- **Major / Boss Fights (Standard Mode, Cap `88 → 90`):** Past-Cap **Pecharunt** (`Lv 90–91`, 3 Bars), Thornguard **Captain Rowe** (`Lv 84–85`), **Gym 17 Celestine Aubade** (`Lv 85–88` Double, Full 6-Mon, Oath Seal → Cap `90`), Past-Cap **Kestrel `K7`** (`Lv 88–92`, Full 6-Mon), optional **Shiv** (`Lv 88`).
