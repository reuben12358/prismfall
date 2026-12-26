# Script: Chapter 15 — "What the Flames Remember" (Frost-Shard War Convoy, Gravenmoor, Vane Hall, Gym 14 Ysolde Ashgrave, Hollow Cathedral Echo, K6, Anja's Capture & Giratina)

> **SUPERSEDED (2026-12-26).** This is the story before the December reboot: do not build, cite or review from it. The built story is `story/50` to `70_REBOOT_SCRIPT_*.md`; the story that ships is v8 (`CANON.md` section 3). See `CANON.md` at the repository root.

> **Levels and caps** in this script are from when it was written (the 12-07 reboot); the game's are in `design/LEVEL_CURVE.md` and `pbs/trainers.txt`.

> **Final playable script** for Chapter 15 (**Act IV — The Drowned Crown**, 2026-12-07 Story Reboot).
> **Scope:** **Duneholt Bazaar** (`201–203`) & **War Convoy** (`930` Bone-Carters' Camp, `926` Glass Dunes, `925` The Steamline, `920` Rimed Sands; later `924/928` Ashkaar Siege Camp & Command Pavilion), **Jawbone Ridge** (`780`), **Vigil** (`770/771`), **Hindmoor** (`781`), **Downflame Road** (`790`), **Gravenmoor** (`380–384` Town, **Vane Hall** `383`, **Lantern Hospice** `384`), **Gym 14 — Ysolde Ashgrave** (`390–395` Hollow Cathedral, `:HOLLOW_CATHEDRAL`), **Noonless Road** (`800`), **Barrow of the Wardens** (`804/805`), **Giratina's Reverse Depths** (`806`, `:INVERSE`), and **The Hush** (`808`, `:BLEED`).
> **Player Level Cap:** **`80`** (beating Gym 14 Ysolde Ashgrave awards the **Candle Seal** and unlocks **Cap `83`**!).
> **Past-Cap Law (Act IV — Standard Story Mode ONLY):** Every major trainer fields **6 Pokémon**. Key story duels and bosses exceed your player cap (`80`): **Kestrel `K6` (`Lv 82–84`, Doublade/Aegislash shuddering at Gauntlet!)**, **Cage-Warden Hesk (`Lv 81–82`)**, and **Rift Boss `Giratina` (`Lv 83–84`, 3 Bars, Altered → Origin Forme!)**!
> **100% Pokémon-World Soul:** Strictly Pokémon, Moves, Synchro-Collars, and Plate/Lattice tech throughout! Marisol's War Convoy carries either **food, milk powder & Hyper Potions** OR **crates of resonant Never-Melt Ice & Frost-Plate Shards** empowering Isenmar's Cryogonal & Lapras storm-weavers!
> **Sources:** `07_ACT_IV.md`, `03_CAST.md`, `09_MYSTERIES_FORESHADOWING.md`, `10_CHOICES_ENDINGS.md` (`:war_convoy`, `:ch15_kestrel`, `:war_prisoner`, `GO_ECHO`), `13_CUTSCENES.md` (`ECHO-1`), `14_WAR_AND_BLESSING.md`, `15_COMEDY.md` (Ch15 `"The Dead Are Bad at This"` + Strict No-Jokes Zone from Vane Hall through end of chapter!), `16_SIDEQUESTS_AND_BONDS.md` (`AN_SMILE_BEHIND_GLASS`, `AN_GIMMIGHOUL_COINS`, `AN_BEHIND_THE_GLASS`, `IS_SAGA_OF_THE_ICE`, `CB_YSOLDE_KESTREL`, `PD_YAMASK_VANE`).

## Conventions
- **Portrait Cast (Multi-Expression `CAST`):** Ysolde, Kestrel, Juno, Odessa, Teo (if `TEO_SAVED`), Anja, Edda, Dominar Hrothgar (`HROTHGAR`), Morwen (`MORWEN` spirit-echo, translucent blue), Archseer Dask (`DASK`, 1-portrait), Sahar, plus PC (`\pf[PLAYER,...]` for **Authored PC Speech #2**!).
- **Plain `[name: X]`:** Caravan-Mother, Sled-Runners, Ashkaar Dragon-Riders, Gale Post Courier, Lantern-Priests, Spirit-Echoes (Aldous, sweeping woman, Vane Hall maid), Ines's singing echo, route/gym trainers.
- **Gym 14 Call:** `Prismfall.gym_battle(pfm_gym(:LEADER_YSOLDE), double: true)` on `:HOLLOW_CATHEDRAL`.
- **K6 Call:** `Prismfall.rival_battle(:RIVAL_KESTREL, "Kestrel", 6, field: :HOLLOW_CATHEDRAL)` (Past-Cap `Lv 82–84`, Full 6-Mon, Gauntlet flickers `:BLEED` mid-battle!).
- **Giratina Call:** `Prismfall::Bosses.wild_battle(:GIRATINA_DEPTHS)` (Past-Cap `Lv 83–84`, 3 Bars, Altered → Origin Forme, `:INVERSE`).
- **Counter `V136` (`CH15_STEP`):** `0` Duneholt War Convoy · `1` Convoy Through & Odessa's Skiff · `2` Vigil Siege News · `3` Gravenmoor: Dask, Ysolde & `"The Dead Are Bad at This"` · `4` Vane Hall Walked · `5` Gym 14 Won (`Candle Seal`, Cap `83`) · `6` Hollow Cathedral Echo (`ECHO-1`, `S141`) · `7` Kestrel `K6` (`S142`, `V114 = 3`) · `8` Morwen's Grave & Ring · `9` War Choice 3 (`:war_prisoner`) · `10` Barrow of the Wardens · `11` Giratina (`S143`) · `12` The Hush (`V102 = 16`).
- **State Set Here:** `S141 CH15_ECHO_DONE`, `S142 CH15_K6_DONE`, `S143 CH15_GIRATINA_DONE`, `V114 KESTREL_STAGE = 3`. Keys: `:war_convoy`, `:ch15_kestrel`, `:war_prisoner`. Game Over: `GO_ECHO`. Key Items: `MORWEN'S RING`, `TALLY-STICKS` ×3 (`OS_CARTERS_DEAD`).
- **Strict No-Jokes Zone:** From crossing Vane Hall's threshold (`V136 3 → 4`) through Morwen's blue Chandelure echo, `K6`, Morwen's grave, Anja's cage, and Giratina! Zero speech-bubble pops or emotes inside Vane Hall, the Echo, or `K6`.

---

# CHAPTER 15 — "What the Flames Remember"

**Chapter start:** `V102 = 15`, `V136 = 0`.
`CHAPTER CARD: Chapter 15, "What the Flames Remember".`
**Quest Log ("Eighteen Roads"):** *First: Marisol's sledges in Duneholt at dawn. Then north to Gravenmoor.*

---

## Maps 201–203 — Duneholt Bazaar: **War Choice 2 (`:war_convoy`)** *(100% Pokémon-Native!)* (`V136 == 0`)
```
(Dawn in Duneholt's Terrace Bazaar. Twelve Mamoswine glacier-sledges wait on waxed sand-runners beneath green awnings. A veiled caravan-mother holds an unlit lantern at the head of the column.)
[name: Caravan-Mother] The Unimprinted. Good.
[name: Caravan-Mother] My house guides you to the glass. Past the glass, the glass is yours.
[name: Sled-Runner] Letter from Captain Reyes. Read quick — Skaldfast's siege closes tonight.
(Marisol's square hand on salt-stained paper:)
"Two cargoes under these tarps. Left: grain, milk powder, and Hyper Potions for Skaldfast's creche and wounded Pokémon. Right: crates of resonant Never-Melt Ice and Frost-Plate Shards to power our Cryogonal and Lapras storm-weavers on the wall. Sledges carry one cargo, not both. Whichever you leave, the caravan-mothers give the bazaar's refugees. Nobody strikes the Unimprinted. Prove it. — M."
```
**CHOICE `:war_convoy`**
```
> Walk the food, milk powder, and healing supplies through. (relief)
  Script: pf_choose(:war_convoy, :relief)
  [name: Sled-Runner] Fifty sacks of milk powder and Hyper Potions!
  [name: Sled-Runner] Thane Eirik'll grumble. Skaldfast's children won't.
> Walk the Never-Melt Ice & Frost-Plate Shards through. (shards)
  Script: pf_choose(:war_convoy, :shards)   # legacy alias :arms
  [name: Sled-Runner] Frost-Plate Shards. Skaldfast's Lapras wall'll freeze the sky.
  [name: Sled-Runner] ...Somebody on the other side won't walk away from it.
> Refuse to walk a war convoy. (refuse)
  Script: pf_choose(:war_convoy, :refuse)
  [name: Caravan-Mother] Then Duneholt's refugees eat today. That's not nothing, child.
  [name: Caravan-Mother] Marisol will be furious. The bazaar is hungrier than she is.
  (Skip straight to Odessa's skiff at Duneholt Gale Post; Steamline remains open for OS_CARTERS_DEAD.)
V136 = 1 (after the walk on :relief/:shards; immediately on :refuse).
```

### Maps 930 → 926 → 925 → 920 — **Crossing the Steamline** (`:BLEED`)
- Walking point into the razor-glass Steamline (`925`), your footsteps quiet the Bleed dome while the Mamoswine sledges trace your exact path (`pf_echo_follow`).
- **`OS_CARTERS_DEAD` Completion:** Break three frozen tally-sticks free from the Steamline glass (an Isenmar scout, an Ashkaar dragon-squire, and an uncounted Duneholt well-woman) to return to Elder Ossa & Zainab at `930`!
- **Critical Patrol Ambush (`925`):**
```
(Roaring wingbeats shatter the steam! A scarred Salamence and Dragonite drop straight across the glass path, flanked by two Ashkaar Dragon-Riders in crimson hide!)
[name: Ashkaar Rider] Halt! Sledges bound for Skaldfast! Under whose banner?!
[if :relief]
  [name: Ashkaar Rider] Everyone claims food. Open the tarp or send out your team!
[if :shards]
  (The rider wrenches the corner tarp back with a gauntleted fist — vivid blue Frost-Plate Shards hiss with freezing vapor!)
  [name: Ashkaar Rider] ...Frost-Plate Shards! Call your Pokémon!
BATTLE: TrainerBattle.start(:ASHKAAR_OFFICER, "Rider Torvald", :ASHKAAR_SOLDIER, "Rider Esk")
# Double Battle on :BLEED (Lv 78–79): Torvald (Salamence 78, Flygon 78, Haxorus 79) + Esk (Dragonite 78, Hydreigon 78, Dragapult 79).
(WIN:)
[if :relief]
  [name: Ashkaar Rider] ...Milk powder and potions. Dominar said no battle-shards past the glass.
  [name: Ashkaar Rider] He never banned milk. Move before the storm closes.
[if :shards]
  [name: Ashkaar Rider] Hrothgar will hear the Unimprinted carries Frost-Shards for Isenmar!
  [name: Ashkaar Rider] Remember who you used to be!
```
- **Map 920 — Rimed Sands (Isenmar Trench-Head):** Sled-runners cheer in hushed voices while Ashkaar **Dragapult & Noivern scouts** wheel high along the ridge overhead.
  - `[if TEO_SAVED]` **Teo** greets you in a frost-rimmed scarf: *"Marisol said you'd come. Said it like a threat. Thanks — for the Fault too, if that was you."*
  - **Gift EventMon:** **Frigibax "Sledge"** (`Lv 45`, Thermal Exchange) — *"Hates the cold, hates dragons, pulled a sledge out of sheer spite. Likes you."*
  - **Sidequest Hook — `IS_SAGA_OF_THE_ICE`:** An Isenmar skald at the Rimed Sands bunker shares the ancient Sea-Titan verse before you lift off.

### Odessa's Corviknight Skiff (`920` / `201`, `V136 == 1`)
```
(A Gale Post skiff drops out of the storm-clouds on twin Corviknight cables. Odessa grins over the rail in brass aviator goggles.)
[portrait: ODESSA, happy] Mail's mail! Climb in, kid!
[name: Odessa] You're overdue at a graveyard, and I've got Vigil's postbag on board.
[portrait: ODESSA, neutral] I fly letters for both armies now. Same sack. Read nothing, know everything.
[name: Odessa] If either crown takes somebody worth fetching, I'll swing back for you.
[name: Odessa] Don't give me that look. They will.
```
*(Odessa's skiff hangout opens at Vigil & Gravenmoor moorings for Mail Call & fast travel.)*

---

## Maps 780, 770–771, 781, 790 — Jawbone Ridge, Vigil Siege News & Hindmoor
- **Jawbone Ridge (`780`, `:MOUNTAIN`):** White rock teeth overlooking brown war-smoke west and Antumbra's fog north; boarded Darkglass headframe (`784`) hung with a Lantern Hollow lamp; **Glassfall Sliver #1**; 3 trainers (`Lv 76–77`, including an Ashkaar deserter: *"Not deserting. Going home the long way."*).
- **Vigil Center (`770/771`, `V136 == 1 → 2` — Siege News):**
```
(A dust-caked Gale Post courier nails a fresh notice to Vigil's board as townsfolk hush.)
[name: Courier] THE SIEGE OF SKALDFAST!
[name: Courier] Ashkaar's dragon-wings have ringed the walls and scorched the Mast Glacier road!
[name: Courier] Ebb Guild Lapras sleds are running midnight supplies from Anchorhold...
[name: Courier] And a Rimed Sands sortie was cut off. Captured by Ashkaar:
[name: Courier] ...Warden Anja Sorrel of Rimeholt.
[name: Courier] Gale Post says you knew her. I'm sorry. She marched west with a ledger.
QUEST LOG: "The Taken" — Anja is held in Ashkaar's Siege Camp. Odessa will return for you.
V136 = 2.
```
- **Wardens' Circular (`771`):** Sahar: *"Duneholt's well is at four feet and rising. Not crying — dust."* Kaito: *"Congratulations."* Sahar: *"I said dust."*
- **Hindmoor (`781`, `:INVERSE`) & Downflame Road (`790`, `:INVERSE`):** Standing pools reflect what lies behind you (deepest pool flashes a dark night ferry carrying a child); **Glassfall Sliver #2** in an ankle-deep pool; flames on `790` burn downward; 5 trainers (`Lv 77–78`).

---

## Maps 380–384 — Gravenmoor: **"Louder"**, **Ines Memory #4**, **Juno at the Gate** & Comedy Scene (`V136 == 2 → 3`)
```
[Grey slate roofs, barrows, ankle-deep mist. Faint translucent spirit-echoes drift through town: a woman sweeping an absent stoop, two children repeating three hopscotch steps, a gentleman waving at blank stone.]
[At the iron gate waits Archseer Imre Dask in his mirror-chip veil.]
[portrait: DASK, neutral] You came by the road. Good. Roads are honest. Mirrors are not.
[portrait: DASK, sad] The echoes are louder since the Fault — since the boy's brass glove.
[name: Dask] Something behind the Glass is listening back.
[portrait: DASK, neutral] You still haven't looked back. Keep not doing it.
[Dask dissolves silently into the fog. Beneath the glowing lantern-pole waits Warden YSOLDE ASHGRAVE in layered black lace—and standing anxiously beside her in a dew-damp green travel shawl, tiny Ralts "Veil" tucked against her collar, is JUNO HALE!]
[portrait: JUNO, sad] \PN! Thank goodness—Odessa dropped me at the south barrow the second we heard Meridian's white airship landed Kestrel here!
[name: Juno] Look, I know I'm supposed to stay in Verdance with the refugees... I just couldn't let him walk into his mother's empty house wearing Voss's glove all by himself!
[portrait: YSOLDE, neutral] The ferry child—and the little Warden who refused to stay home. I've waited ten years for you, \PN—and for him.
[Ysolde's pale, warm eyes drop to the tarnished silver Choir tuning-fork gleaming softly against your coat strap. Her breath hitches with sudden, luminous tenderness.]
[portrait: YSOLDE, sad] ...Oh. Oh, my dear—Ines's Choir fork. You brought it all the way across the strait to "M."
[name: Ysolde] After late rehearsals in AF 289, your mother and Morwen used to sneak into the Hollow Cathedral's dark nave at midnight, tapping that exact silver fork against the limestone pillars so Morwen's Mismagius could harmonize in the echoes.
[name: Ysolde] And the rainy night before Ines fled down to Edda's ferry, she crept into Vane Hall's nursery, kissed six-year-old Kestrel's sleeping forehead, and whispered: "Play fair for both of them, little star."
[portrait: YSOLDE, sad] Kestrel arrived on Meridian's white airship an hour ago. Went straight up the hill to Vane Hall—nobody's lived there since AF 290 except dust and ghosts.
[portrait: JUNO, neutral] Let's go up together, \PN. Even if he yells at both of us, he shouldn't walk through that door alone.
[portrait: YSOLDE, neutral] Take a slow breath first. The dead aren't gone in Gravenmoor—they're just very bad at conversation.
V136 = 3.
```

### Comedy Scene Ch15 — **"The Dead Are Bad at This"** *(Strictly BEFORE Vane Hall!)*
*(Verbatim from `15_COMEDY.md` §4!)*
```
[portrait: YSOLDE, neutral] This is Aldous. Passed in AF 211. Waving at where the door used to be.
> Hello, Aldous.
[portrait: YSOLDE, happy] Oh, he's thrilled! He'll announce "someone said hello" at six forever.
[name: Ysolde] My sincere apologies to the next Ghost Warden.
```
- **Sidequest Hooks in Gravenmoor (`380–384`):**
  - **`AN_ALDOUS_DOOR`:** Find AF 211's town map in the Hospice (`384`) and lean Vane Hall's cellar door against Aldous's barrow-stone so he finally walks home at 6:00!
  - **`AN_GIMMIGHOUL_COINS`:** Lantern-priest at the collection plate (`380`).
  - **`AN_SMILE_BEHIND_GLASS`:** Mirror-glass artisan by Gravenmoor's barrow steps (`380`).
  - **Ysolde's Hospice Hangout (`384`):** Reading softly to dying patients before dusk.

---

## Gravenmoor Gate: **A Letter That Can't Be Posted** *(Voice-Polished — story weak-spot fix #4, design/STORY_WEAK_SPOTS.md)*
```
[The Center Circular on your belt chirps once. ILSA MARR, calling from Lucent's quiet corridor — her voice clipped and careful, listening ahead of your answer.]
[portrait: ILSA, neutral] You'll reach Wyrmrest before any courier I could trust. I wrote to Sigrun. I can't post it — she'd spot my wax and feed it to a brazier.
[name: Ilsa] It isn't an apology. Honestly, I'm not sure what it is. Will you put it in her hand?
> "I'll carry it."
  \pf[PLAYER, neutral] I'll carry it.
  [portrait: ILSA, happy] Thank you. Don't break the wax. ...Not that you would. I'd hear you thinking about it from three kingdoms away.
[A Gale Post runner drops a slim packet into your pack at the gate — KEY ITEM: ILSA'S LETTER, sealed in Lucent's plain grey wax.]
```

## Map 383 — Vane Hall *(STRICT NO-JOKES ZONE BEGINS! `V136 == 3 → 4`)*
*(Unlike Act I's playful Thistledown Manor, Vane Hall is genuinely aching and quiet. Zero emotes, zero speech-bubble pops!)*
```
[Juno pauses gently at the rusted front gate beside Sweetpea: "He'll shut down completely if I crowd him inside—I'll wait by the Cathedral steps so he knows Team Compost didn't give up on him."]
[Dust-sheeted parlor, a tall clock frozen at 11:40. In the quiet dining room, a lonely Polteageist carefully sets three empty porcelain cups around a cold table. Through the stairwell drift hushed Phantump and a weeping Yamask cradling its pale human-face mask.]
[In the entry hall stands Kestrel in his white sponsor coat, his Meridian Resonance Gauntlet humming faintly on his left wrist. He does not turn around.]
[portrait: KESTREL, neutral] Go away.
[Neither of you moves.]
[portrait: KESTREL, angry] Fine. Walk behind me if you want—just don't touch a single thing in here.
```
*(Five chronological clock-rooms open in sequence: `11:00` → `11:10` → `11:25` → `11:35` → `11:40`.)*
1. **Parlor (`11:00`):** Younger Grandmother Hesper laughing over cards. Kestrel: *"...She laughed. I forgot she did that."*
2. **Nursery (`11:10`) — The Crayon Drawing & The Childhood Shadow-Puppet Memory:**
   ```
   [Blue twilight blooms softly across the cold nursery hearth. Morwen sits on the rug reading a ferryman story while rain lashes the leaded panes—and pinned crookedly beside the headboard hangs Kestrel's faded toddler crayon drawing: TWO LITTLE KIDS HOLDING HANDS IN FRONT OF A LIGHTHOUSE—HIM AND YOU.]
   [Suddenly the blue hearth-echo brightens against the ceiling! MORWEN'S GOLDEN AEGISLASH tilts its gleaming shield and ribboned hilt across the lamplight—casting giant, playful SHADOW-PUPPETS across the nursery wall: a bobbing Lapras gliding over waves, then a clumsy Skwovet chasing its own tail during an AF 289 thunderstorm!]
   [Beneath a shared wool quilt, SIX-YEAR-OLD KESTREL cries out in dismay as his fig drops into the fireplace soot—and FIVE-YEAR-OLD YOU immediately breaks your own sticky fig straight down the middle, pressing the bigger half straight into his smudged palm while Aegislash makes the shadow-Lapras bow!]
   [Kestrel freezes utterly motionless in the nursery doorway, staring at the fading shadow-Lapras on the ceiling. His voice cracks clean in two.]
   [portrait: KESTREL, shocked] ...The thunderstorm. AF 289.
   [portrait: KESTREL, sad] I dropped mine in the ash, and you broke yours in half and handed me the bigger piece...
   [portrait: KESTREL, angry] Stop. Shut up. Don't look at those drawings—don't touch them!
   [Glassfall Sliver #3 rests behind the wooden model ferry after he stalks out.]
   ```
3. **Morwen's Study (`11:25`):** Morwen sealing a letter in silent tears: *Kestrel, when he's ready.* Beside her desk hovers the estate's faithful **Yamask** — hooking **`PD_YAMASK_VANE`** (*Pokédex: cries staring at the mask of the face it wore when human; helping reunite it with Morwen's concert ribbon calms the study*).
4. **Servants' Stair (`11:35`):** Maid crying *"The Warden's not back yet!"* Hesper's voice offstage: *"Then bolt the doors."*
5. **Main Hall (`11:40`):** The front door blows open onto empty fog; the clock stops dead. Kestrel, barely audible: *"They said she ruined us at the Festival. Then they sold the horses."*
*(Optional Music Room: one warm teacup — static **Antique Sinistea**, `Lv 76`, Cursed Body.)*
```
[At the front steps, Kestrel stares down through the fog toward the Hollow Cathedral's spire.]
[portrait: KESTREL, neutral] Voss says that whole night is still caught inside the Cathedral's stone.
[name: Kestrel] And I've got a gauntlet tuned to play it back.
[portrait: KESTREL, angry] Go win your badge. I'll be at the altar. You're watching every second of it with me.
V136 = 4.
```

---

## Gym 14 — The Hollow Cathedral (`390–395`, `:HOLLOW_CATHEDRAL` · Cap `80`)
- `390` Narthex (bell-rope living/dead shift) · `391/392` Living & Dead Naves · `393` Requiem Crypt (**Morwen's silent echo** mirrors your last 12 steps to hold the switch!) · `394` Arena · `395` Morwen's Chapel (Mastery: Magical Seed ×2, Spell Tag, lectern inscription: *"Keep him. Keep the other one. Keep the ferryman's lamp lit. I will carry the name. — M."*).
- **Gym 14 Trainers (6, Lv 77–79):** Channeler ×3, Revenant Gentleman, Lady, Mourner-Acolyte.

### Map 394 — Warden Ysolde Ashgrave (`Ghost`, Double Battle, Full 6-Mon · Cap `80`)
```
[portrait: YSOLDE, neutral] Morwen trained me right where your boots stand, \PN.
[name: Ysolde] She taught me the dead fight beside the living in this nave—so be worth standing beside.
[portrait: YSOLDE, sad] After our bout, Kestrel is going to force open a memory I cannot hold back for him anymore.
[name: Ysolde] Win cleanly, please. Both of you will need every ounce of steadiness for what follows.
BATTLE: Prismfall.gym_battle(pfm_gym(:LEADER_YSOLDE), double: true)
# LOCKED Full 6-Mon Requiem Team (Cap 80):
# Sableye (77) + Dusknoir (78, spirit-world radio guide!) · Gengar (78) + Froslass (79)
# Mismagius (79) + Ace: Chandelure (80, cobalt spirit-flames reveal lingering soul-memories!)
```
- **Mid-battle (Chandelure flares cobalt):** *"She would have loved you. She loved anyone who wouldn't stay down."*
```
[WIN:]
[portrait: YSOLDE, neutral] There. Morwen's nave has a worthy new name in it.
RECEIVE: CANDLE SEAL (Badge 14 — Unlocks Player Level Cap 83!) & TM30 SHADOW BALL.
[High in the nave, a ghostly choir swells! Ysolde's lantern flickers bright cobalt blue!]
[portrait: YSOLDE, panic] He's started at the altar. Hurry!
V136 = 5.
```

---

## Living Nave (`391`): **The Chandelure Spirit-Echo (`ECHO-1`)** *(STRICT NO-JOKES ZONE! `V136 == 5 → 6`, `S141`)*
```
[Kestrel stands before the Spooky Plate plinth, Meridian Gauntlet blazing harsh white.]
[portrait: YSOLDE, sad] Kestrel — please, not like this! She made me swear to wait until your hands were steady—
[portrait: KESTREL, angry] Ten years of "when he's ready," Ysolde! Watch me be ready!
[He slams the glowing Gauntlet straight onto the plinth! Ysolde's CHANDELURE erupts in towering cobalt spirit-flame while Morwen's MISMAGIUS lifts a trembling choral hymn!]
[CUTSCENE ECHO-1: "AF 290, Through Her Eyes" — Cobalt spirit-silhouettes engulf the nave!]
[Crownhaven Basilica, AF 290, seen through Morwen Vane's eyes. Ines sings in the Prism Choir loft. Behind the velvet curtain crouch brass Meridian collector-dials and a young, eager Aurelian Voss pushing hair from his eyes as the needles climb.]
[Valen's Crown flares blinding white — and cracks like a shattered bell! A single colorless star-splinter rockets straight into five-year-old YOU in the front row!]
[A Glassfall wave turns forty spectators to silent crystal. Morwen dives straight across you behind her raised AEGISLASH, shielding you under her Warden's coat as Valen cries from his knees: "Find the child! Whatever it costs!"]
[Cut to a dark vestry. Morwen kneels beside sleeping, glowing five-year-old you while Ines shakes at the door.]
[portrait: MORWEN, neutral] Take them. Edda's boat leaves at midnight. I'll carry the name. Go!
[Morwen's Mismagius gently waves violet mist across your sleeping eyes like a drawn curtain. The door shuts. Alone on the stone floor, Morwen bows her head.]
[portrait: MORWEN, sad] Kestrel. I'm sorry.
[Sixty frames of total silence. Then, impossibly, Morwen's blue spirit-echo turns her head across ten years and looks straight at YOU.]
[portrait: MORWEN, neutral] Little one. You came back.
[name: Morwen] I told her not to let you.
[The cobalt flames gutter out in absolute quiet.]
Switch S141 CH15_ECHO_DONE = ON. V136 = 6.
```

### Choir Loft — **Game Over `GO_ECHO` ("Echo")** *(Between Echo & `K6`)*
```
[High in the choir loft, a translucent figure with pinned hair still sings the unbroken hymn: Ines.]
> Stay and listen? (1st) -> Stay: "It's the warmest voice you've ever known." / Go (to K6).
> Stay and listen? (2nd) -> Ysolde cries from afar: "Echoes only open one way!" Your hand on the rail turns see-through.
> Stay and listen? (3rd) -> Stay: Script: Prismfall.game_over(:GO_ECHO)
  # Epitaph: "You stayed for the song. Gravenmoor has one more echo now. It sings harmony."
```

---

## Altar Step (`391`): **Rival Climax — Kestrel `K6` & The Trio's Fracture** *(Past-Cap `Lv 82–84` vs. Cap `80`! `V136 == 6 → 7`, `S142`)*
```
[Kestrel stands where the blue echo faded, Gauntlet smoking, staring at you in shattered disbelief.]
[if choice(:ch12_letter) == :send]
  [portrait: KESTREL, angry] You mailed me her letter to your mother — and still walked in here to watch it play out.
[portrait: KESTREL, angry] My whole life for you.
[name: Kestrel] They called me the Glassfall boy. Grandmother spat on her name while I watched from the lighthouse stairs.
[portrait: KESTREL, crying] And the whole time... she destroyed herself—she left me behind—saving YOU!
[His brass Resonance Gauntlet screams jagged violet! Out of its antique Poké Ball glides Kestrel's DOUBLADE—and REFUSES TO FACE HIM! Its twin flat blades physically rotate 180 degrees away from Kestrel's Gauntlet-wrapped wrist, blue sashes hanging stiff and mute as steel rings rattle in agonized protest!]
SE: steel_recoil_chime
[portrait: KESTREL, crying] Even you won't look at me now?! Turn around, Doublade—FIGHT!
WARNING: PAST-CAP RIVAL CLIMAX! Kestrel K6 fields Lv 82–84 Pokémon (Player Cap: 80)!
BATTLE: Prismfall.rival_battle(:RIVAL_KESTREL, "Kestrel", 6, field: :HOLLOW_CATHEDRAL)
# Full 6-Mon Past-Cap Team (Lv 82–84):
# Weavile (82) · Chandelure (82) · Scizor (83) · Hydreigon (83) · Starter Counter (83)
# Ace: Doublade "Morwen" (84 — physically turns away from Kestrel's Gauntlet; Gauntlet overloads field to :BLEED for 1 turn on Mon #4!).
```
**Post-Battle — AUTHORED PC SPEECH #2 (`CHOICE :ch15_kestrel`)**
```
[Kestrel sinks to one knee on the altar step, recalling his silently turned-away Doublade without looking up.]
> "I'm sorry. I didn't know. I'd give it back if I could." (sorry)
  Script: pf_choose(:ch15_kestrel, :sorry)
  \pf[PLAYER,sad] I'm sorry. I didn't know. I'd give it back if I could.
  [portrait: KESTREL, sad] ...You can't. That's the whole problem. You can't.
> "I was five. She chose. Don't you dare make her choice my crime." (she_chose)
  Script: pf_choose(:ch15_kestrel, :she_chose)
  \pf[PLAYER,angry] I was five. She chose. Don't you dare make her choice my crime.
  [portrait: KESTREL, angry] ...There you are. I wondered if anybody was actually in there.
> "...Your mother saved my life. I'm going to make it worth it." (resolve)
  Script: pf_choose(:ch15_kestrel, :resolve)
  \pf[PLAYER,neutral] ...Your mother saved my life. I'm going to make it worth it.
  [portrait: KESTREL, neutral] Then you'd better. You'd better.
[Kestrel pushes himself upright and walks blindly down the nave toward the open doors. Waiting on the foggy Cathedral steps stands JUNO HALE—reaching out to catch the white cuff of his Meridian coat as he brushes past.]
[portrait: JUNO, crying] Kestrel—stop! Please don't walk back onto Voss's airship like this! We're still your friends—
[Kestrel stops for one terrible, motionless second—looking down at Juno's green-gloved fingers gripping his sponsor coat—then pulls his arm cleanly free without meeting her eyes.]
[portrait: KESTREL, sad] ...Let go, Hale. There isn't any Team Compost left.
[He disappears into Gravenmoor's fog. Juno stays frozen on the cold steps, hand still raised in empty mist while Sweetpea wraps a gentle arm around her shoulders. The Act I trio fractures completely.]
[portrait: JUNO, crying] ...He didn't even yell at me, \PN. That's how I know we're losing him.
Switch S142 CH15_K6_DONE = ON. Variable V114 KESTREL_STAGE = 3. V136 = 7.
```

### Moor's Edge — **Ysolde ↔ Kestrel Healing Seed (`CB_YSOLDE_KESTREL`)**
```
[From the Cathedral steps, you and Juno watch Ysolde catch up to Kestrel at the edge of the mist. She holds out two things: a Poké Ball containing Morwen's faithful MISMAGIUS, and Morwen's wax-sealed letter.]
[Kestrel takes Mismagius — stares long and trembling at the letter — shakes his head once, and vanishes into the fog. Ysolde tucks the unbroken letter carefully inside her coat and walks slowly back to you.]
[portrait: YSOLDE, sad] He thought I stole her chair for ten years.
[name: Ysolde] Valen wanted a compliant puppet on the Ghost seat. I held it shut for Morwen.
[name: Ysolde] She made me swear to give him that letter when he was ready.
[portrait: YSOLDE, sad] Nobody is ever ready. Still — I'm good at keeping things.
[portrait: JUNO, sad] I have to fly back to Verdance before Maelis moves on the refugee tents... \PN, promise me when you catch up to him next, you won't let Voss keep him.
```
*(Optional sidequest **`CB_YSOLDE_KESTREL`**: Visit Morwen's study & Hospice with Ysolde afterward to recover Morwen's old concert program — deepening Ysolde's bond and unlocking bonus Ch20 Semifinal dialogue!)*

---

## Barrows Below Lantern Hospice (`384`): **Morwen's Grave, Ines's Tuning-Fork & Morwen's Ring** (`V136 == 7 → 8`)
```
[Plain grey stone carved with two letters: M.V. Kneeling in a salt-stiff sea-coat laying wet kelp-flowers on the turf is Captain Edda Morrow.]
[portrait: EDDA, neutral] Sprog. Took you out on the night ferry. Brought you back on the last.
[name: Edda] Tide's got a sense of humour. She paid me off her own hand with this.
[She holds out a heavy ring of black glass and silver holding a faint colorless chip.]
[portrait: EDDA, sad] Nearly sold it twenty times. Couldn't. Her boy should have it.
[name: Edda] Give it to him when he won't throw it in the sea.
RECEIVE: MORWEN'S RING (Key Item — unlocks Kestrel's Mega Scizor in Ch18/20!).
[Before rising, you draw INES'S TUNING-FORK from its salted linen and tap it softly once against the carved grey stone marked M.V.]
SE: tuning_fork_chime
[One pure, luminous silver note rings clean across the misty barrows—answering the sea-wind from a hundred miles away. Edda blinks fast and scrubs a rough knuckle across her cheek.]
[portrait: EDDA, sad] ...There you go, Ines. Returned safe to "M."
[portrait: EDDA, neutral] Dovetail's moored at Hindmoor staithe. Smuggling mail and medicine now. Come find me if you need a deck under your boots.
V136 = 8.
```
*(Opens **Edda's Hangout** at Hindmoor staithe `781`.)*

---

## Maps 924 & 928 — **War Choice 3: The Taken (`:war_prisoner`)** (`V136 == 8 → 9`)
```
(At Gravenmoor's mooring, Odessa drops her skiff down through the clouds.)
[portrait: ODESSA, neutral] Told you. Somebody worth fetching. Climb in.
[name: Odessa] I drop you on the Glass Dunes — Ashkaar's Hydreigon pickets knock down skiffs.

(Map 928 — Ashkaar Command Pavilion. White oath-brazier burning beside an empty black-glass relic stand. Sitting ramrod-straight inside an iron wyvern-cage: Warden Anja Sorrel.)
[portrait: HROTHGAR, neutral] Speak true before the brazier, Unimprinted.
[name: Dominar Hrothgar] My daughter's friend. The Thane's sister's friend. Come to buy a Warden?
[portrait: ANJA, neutral] Tell Eirik I'd have signed for the heaters again. Tell him that first.
```
**CHOICE `:war_prisoner`**
```
> Break Anja out tonight through the Steamline. (free)
  Script: pf_choose(:war_prisoner, :free)
  WARNING: PAST-CAP OFFICER! Cage-Warden Hesk fields Lv 81–82 Pokémon (Player Cap: 80)!
  BATTLE: TrainerBattle.start(:ASHKAAR_OFFICER, "Cage-Warden Hesk")
  # Haxorus 81, Volcarona 81, Salamence 82, Hydreigon 82 on :BLEED.
  (WIN: You lead Anja straight across the Steamline in your Bleed-quieting footprints!)
  [portrait: ANJA, neutral] I'll start a new ledger. Your name goes on line one.
> Broker a mutual exchange at the caravan well under the bone-carters' banner. (exchange)
  Script: pf_choose(:war_prisoner, :exchange)
  (Dawn at the sacred well under Elder Ossa & Zainab's white banner. Both crowns hold back their Pokémon as Hrothgar's nephew crosses east and Anja walks west.)
  [name: Zainab] No blood at a well. Oldest law in the sand. Walk slow — I'm writing this down.
  [portrait: ANJA, neutral] First thing those two crowns agreed on since AF 290. Write that too.
> Leave it to the crowns. (leave)
  Script: pf_choose(:war_prisoner, :leave)
  [portrait: HROTHGAR, neutral] Wise. Or cold. Even the brazier can't tell them apart.
  [portrait: ANJA, sad] Count it. Somebody should.
V136 = 9.
```

---

## Maps 800, 804–806 & 808 — Barrow of the Wardens, **Rift Boss `Giratina`** & The Hush (`V136 == 9 → 12`)
- **Noonless Road (`800`, `:INVERSE`):** Sun frozen at 11:45; milestone `NOON, 1 MILE`; **Glassfall Sliver #4**; 3 trainers (`Lv 78–79`).
- **Barrow of the Wardens (`804/805`):** Eighteen alcoves of grey-glass Plate replicas; ringing the Bell of AF 211 at 6:00 wakes static **Bronzong "Six O'Clock"** (`Lv 78`, Heavy Metal). At the rear, a stone trapdoor opens downward straight into an upside-down sky! (`V136 = 10`.)
- **Map 806 — Giratina's Reverse Depths (`:INVERSE` — Past-Cap `Lv 83–84` vs. Cap `80`!):**
```
(Floating obsidian islands in an inverted sky, waterfalls rising upward. At center, a jagged mirror-tear bleeds grey light into the Hollow Cathedral's nave!)
(Six vast shadow-wings and a crown of golden ribs drag halfway through the glass. Along its flank runs a pale glass wound — furious, ancient, and in pain!)
WARNING: PAST-CAP RIFT TITAN! Giratina is Lv 83–84 (3 Bars, Altered → Origin vs. Cap 80)!
BOSS BATTLE (Multi-Bar — 3 Bars): Prismfall::Bosses.wild_battle(:GIRATINA_DEPTHS)
# Lv 83–84 · Altered Forme (Bars 1–2) → Origin Forme (Bar 3) on :INVERSE!
(WIN: Giratina does not flee. It meets your eyes with the same deep recognition as Kyogre and Groudon — then grips both edges of the sky-rift in its claws and pulls the tear shut like a sailor mending a net.)
(The hairline wound along its flank stays open — explaining the thin Glass-rifts behind Velmora's optional cameos!)
Switch S143 CH15_GIRATINA_DONE = ON. V136 = 11.
```
*(S143 unlocks **`AN_BEHIND_THE_GLASS`** back in Lucent! Note: The dormant black-glass pane at the Depths' far edge is strictly **PARKED** per Rule #10 until Main Story is 100% complete — no active Ruin Route divergence triggers here yet.)*

- **Map 808 — The Hush (`:BLEED`, `V136 == 11 → 12`):**
```
(Complete silence — BGM, BGS, and SE mute across the moor. Footsteps appear only as silver ground ripples; wild cries bloom as silent rings. Glassfall Sliver #5 rests inside a still ripple.)
(At the far edge, sound rushes back: wind, birds, then distant thunder of iron foundry hammers — Cogsworth!)
(In your pocket, Morwen's Ring feels cold. Beneath your collar, the scar burns warm.)
V136 = 12. Variable V102 STORY_CHAPTER = 16.
QUEST LOG: "Eighteen Roads" — North-east across the Slag Mesa to Cogsworth Foundry (Gym 15).
```

---

## Map 106 — Ferrow Lighthouse, the Lamp Room (optional, after `ECHO-1`): **Hesper's Rag** *(Voice-Polished — story weak-spot fix #7, design/STORY_WEAK_SPOTS.md)*
```
[After the Cathedral echo, your Center Circular pings: "Come climb the stairs when you've got breath. — Hesper, Ferrow Light." Up in the lamp room, HESPER polishes the brass Fresnel lens with the same grey oil-rag she dropped the day you landed.]
[portrait: HESPER, sad] Dropped this clean on the boards when you stepped off the Dovetail. Expect you wondered why.
[name: Hesper] Seen you once before, sprog. AF 290. Edda's night ferry running dark through a pea-soup strait fog.
[name: Hesper] Woman in a wet black coat stood by the rail, small bundle tucked inside her lapel. Never once took her eyes off my lantern.
[name: Hesper] Looked at that flame like it was the only nail holding her upright.
[name: Hesper] I kept the wick high till sunrise. Burned through a week's whale-oil. Never wrote it in the harbour log.
[She folds the grey rag twice and lays it square on the salt-frosted sill.]
[portrait: HESPER, neutral] You came up that gangway ten years later with one hand pressed to your ribs, same way she held you.
[name: Hesper] Knew you on sight. Just didn't know whose heart you were carrying. Now I do.
```

## Event, Sidequest & Roster Checklist (Chapter 15)
- **All 6 Sidequests (`16_SIDEQUESTS_AND_BONDS.md`) Hooked:** `AN_SMILE_BEHIND_GLASS` (`380`), `AN_GIMMIGHOUL_COINS` (`380`), `AN_BEHIND_THE_GLASS` (opens post-`S143`), `IS_SAGA_OF_THE_ICE` (`920`), `CB_YSOLDE_KESTREL` (`383/384`), `PD_YAMASK_VANE` (`383`) + `OS_CARTERS_DEAD` completion (`925/930`) & `AN_ALDOUS_DOOR` (`380/384`).
- **Regular Trainers (17, Lv 76–80, Standard Mode):** `780` (3), `781` (3), `790` (2), Gym 14 (6), `800/804` (3).
- **Major / Boss Fights (Standard Story Mode, Full 6-Mon / Past-Cap):** Steamline Patrol Torvald & Esk (`78–79`), Gym 14 Ysolde Double (`77–80`, Cap `80`, Ace Chandelure), Kestrel `K6` (`82–84` vs Cap `80`), Cage-Warden Hesk (`81–82`), Rift Boss Giratina (`83–84`, 3 Bars, Altered → Origin).
