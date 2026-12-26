# Script: Chapter 19 — "Glass & Fire" (Wyrmrest Citadel, Gym 18 Sigrun Ashfall, Awakening Reshiram, Battle of the Glass Dunes & The 18-Tone Chord)

> **SUPERSEDED (2026-12-26).** This is the story before the December reboot: do not build, cite or review from it. The built story is `story/50` to `70_REBOOT_SCRIPT_*.md`; the story that ships is v8 (`CANON.md` section 3). See `CANON.md` at the repository root.

> **Levels and caps** in this script are from when it was written (the 12-07 reboot); the game's are in `design/LEVEL_CURVE.md` and `pbs/trainers.txt`.

> **Final playable script** for Chapter 19 (**Act V — Sovereign**, 2026-12-10 Story Buff-Up).
> **Maps:** The Truce Road (`860` Gloamwood, `861` Thornwar Marches, `870` Thornwatch, `872` Wyrmspine), **Wyrmrest Citadel** (`460–462`, Gym 18 `470–475`, Wyrmscar Rift `864/865`), **The War Theatre** (`920` Rimed Sands, `924` Siege Camp, `925` Steamline, `926` The Glass Dunes, `928` Command Pavilion, `929` Observers' Mesa, `930` Bone-Carters' Camp), then `868` Rainbow Scar, `892` Dominar's Toll, `880/890/893` Pilgrim Road, `884–886` Sovereign's Ascent OR `888` Glassfall Scar → Crownhaven's Gate.
> **Player Level Cap:** **`90`** for Gym 18 Sigrun Ashfall → earning **Badge 18 (Drake Seal — ALL 18 BADGES!) UNLOCKS FESTIVAL CAP `95`!**
> **100% Pokémon-Native War Law (ZERO Mundane Weapons!):** Every clash on the Glass Dunes runs strictly through Pokémon, Moves, Fields, and Elemental Shards — **Isenmar's Ice/Sea Leviathan hosts** (`Mamoswine, Avalugg, Lapras, Walrein, Gyarados, Cryogonal` storm-weavers carrying **Never-Melt Ice / Frost-Plate Shards**) vs. **Ashkaar's Dragon-Rider wings** (`Salamence, Flygon, Haxorus, Dragapult, Hydreigon` bearing **Charcoal / Flame-Plate Ember-Crystals**), colliding beneath **Kyogre's `Origin Pulse`** and **Reshiram's `Blue Flare`** (`:DESERT → :WATER_SURFACE → :GLASS_DUNES`)!
> **Order:** Follows `story/37_SCRIPT_CH18.md`. Chapter 20 (`39_SCRIPT_CH20.md`, *"The Festival of Champions"*) follows.
> **Sources:** `08_ACT_V.md`, `14_WAR_AND_BLESSING.md` Part B, `13_CUTSCENES.md` (`WAR-1`), `10_CHOICES_ENDINGS.md` (`:ch19_oath`, `:ch19_dominar`, `:war_climax`, `:war_terms`, `GO_LIARS_PYRE`), `15_COMEDY.md` (Ch19 `"Weighed"`), `16_SIDEQUESTS_AND_BONDS.md` (`NA_MEMORY_KATA`, `AS_DRAGONSWORN`, `CB_ILSA_SIGRUN_1`, `PD_SALAMENCE_WING`, `SQ_WAR_MEDIC_EVAC`).

## Conventions
- **Zero Narration Boxes:** All action, movement, weather transitions, and Pokémon cries live strictly in `[bracketed stage directions]`, never printed as prose narration boxes.
- **Portrait Cast (Multi-Expression `CAST`):** Sigrun, Dominar Hrothgar (`HROTHGAR`), Anja (if `:war_prisoner != :leave`), Marisol, Larch (radio), Edda, plus 1-portrait side cast: Prince-Elector Kassan (`KASSAN`), Dr. Quent (observing).
- **Plain `[name: X]`:** Gate-Guard, Dragon-Riders, Isenmar Trench-Scouts & Hirdmen, Ashkaar Ember-Riders, Thornwatch Captain Brome, Bone-Carters (Elder Ossa & Zainab), Wardguard Sergeant, Saltmere Road-Hand, Thane Eirik, route & gym trainers.
- **Gym 18 Call:** `Prismfall.gym_battle(18)` on `:DRAGONS_DEN` — **Full 6-Mon Dragon-Lord Team (`Cap 90`):** `Flygon (87)` · `Dragapult (88)` · `Haxorus (88)` · `Kommo-o (89)` · `Baxcalibur (89)` · **Ace: `Mega Salamence (90)`**! Unlocks **Cap `95`**!
- **War Legend Bosses:** `:RESHIRAM_GLASS_DUNES` (`Lv 92–93`, 3 Bars, `:DESERT → :WATER_SURFACE → :GLASS_DUNES`) or `:KYOGRE_GLASS_DUNES` (`Lv 92–93`, 3 Bars) if backing Ashkaar — or `:RESHIRAM_WYRMREST` (`Lv 92–93`) at the Rift on `:war_legend == :neither`. (`:catch => false` — rematched & catchable in Cap 100 Post-Game!)
- **Counter `V140` (`CH19_STEP`):** `0` Truce Road · `1` Wyrmrest Gate · `2` `"Weighed"` · `3` Wyrmscar Rift Oath (`S153`) · `4` Gym 18 Won (`Drake Seal`, Cap `95`!) · `5` Word from Front & Night Flight · `6` Dry Tide (`:war_climax`) · `7` Lines & Partner Tag Battle · `8` `WAR-1` Beam Clash & Legend (`S154`) · `9` Truce, 18-Badge Chord & Observers · `10` Dominar (`:ch19_dominar`) & Armistice (`:war_terms`) · `11` Rift Reshiram (if `:neither`) & Reshiram's Bow · `12` Rainbow Scar & Pilgrim Road · `13` Crownhaven Gate (`V102 = 20`).
- **State Set Here:** `S153 CH19_OATH_SPOKEN`, `S154 CH19_RESHIRAM_DONE`. Keys: `:ch19_oath`, `:war_climax`, `:war_terms`, `:ch19_dominar`. Game Over: `GO_LIARS_PYRE`.
- **Strict No-Jokes Zone:** From the courier arriving with word from the front (`V140 4 → 5`) through the entire Battle of the Glass Dunes and Truce (`V140 9`)! `"Weighed"` (`V140 1 → 2`) is the chapter's warm laugh before the storm.

---

# CHAPTER 19 — "Glass & Fire"

**Chapter start:** `V102 = 19`, `V140 = 0`.
`CHAPTER CARD: Chapter 19, "Glass & Fire".`
**Quest Log ("Eighteen Roads"):** *Cross the Thornwar Marches to Wyrmrest Citadel. Earn the 18th Seal from Sigrun Ashfall — then march to Crownhaven.*

---

## Maps 860, 861, 870 & 872 — The Truce Road & The Wyrmspine (`V140 == 0`)
- **Gloamwood Edge (`860`, `:FAIRY_TALE`):** Eternal twilight thins back to daylight; behind the last hanging hawthorn lantern sits **Glassfall Sliver #1**. 2 trainers (`Lv 85`: Lass Bramble, Pokéfan Hollin).
- **Thornwar Marches (`861`):** House-tall thorn hedges overgrown across ancient Elowen–Ashkaar walls under steady rain.
  - **Deserter Rain-Camp:** Gift **Goomy "Puddle"** (`Lv 55`, Hydration) from a runaway Isenmar scout: *"Followed me all the way off the glacier. Likes the rain. Nice to travel with somebody who still likes weather."*
  - 3 trainers (`Lv 85–86`: Hiker Old Corran, Ace Trainer Isolde, Ex-Rider Brann-no-relation).
- **Thornwatch (`870`):** Border watch-town with a hawthorn bell-tower (**Glassfall Sliver #2** behind the bell). Optional duel: **Watch-Captain Brome** (`Lv 87`: Bronzong, Brambleghast, Ferrothorn, Hydrapple "Windfall") + Bell-Ringer Mr. Peal (`Lv 86`).
- **The Wyrmspine (`872`, `:MOUNTAIN`):** Red volcanic ridges steaming with hot springs. Static **Turtonator "Ember"** (`Lv 86`, Shell Armor) naps beside **Glassfall Sliver #3**. 3 trainers (`Lv 86–87`: Dragon Tamer Ysra, Black Belt Master Ruo, Bird Keeper Kesh).
- *(Sidequest Note: Returning trainers can also finish **`NA_MEMORY_KATA`** in Nadir and **`AS_FORGE_REMEMBERS`** in Cindervault before the final push!)*

---

## Maps 460–462 — Wyrmrest Citadel: **The Last Gate** (`V140 == 0 → 2`)
```
[A red-cliff fortress-city carved directly into volcanic basalt. Dozens of iron dragon-perches stand hauntingly empty — almost every riding wing already flown west toward Ossaria's dunes. At the bronze main arch, two dragonhide guards cross halberd-staves adorned with Charcoal talismans until Sigrun Ashfall steps calmly onto the sunlit parapet above beside her massive coiled Salamence.]
[name: Gate-Guard] Halt! By Dominar Hrothgar's war edict, Wyrmrest is barred to Meridian badge-cases!
[name: Gate-Guard] Turn your heels back toward the lowlands, Zenith errand-runner!
[portrait: SIGRUN, neutral] Open the arch.
[Her voice isn't loud — it just carries cleanly down the red stone like a low drum. Salamence spreads one crimson wing lazily, rattling loose shale off the merlons.]
[name: Gate-Guard] My lady, your father sealed the citadel at dawn—
[portrait: SIGRUN, angry] My father took three wings west to burn Ossaria's sand. He isn't standing on this wall. I am.
[portrait: SIGRUN, neutral] Wyrmrest is the eighteenth gate. Dragons never let anything pass they haven't weighed themselves.
[name: Sigrun] I do the weighing here. Not Hrothgar. Open it before Salamence lands on your boots.
[The bronze gates groan wide. Sigrun drops twelve feet cleanly off the parapet, lands without staggering, and sizes you up from muddy shoes to badge case.]
[portrait: SIGRUN, neutral] Seventeen seals, and still walking upright. Better odds than half the riders my father drafted.
[name: Sigrun] You don't step into my Weighing Hall yet, kid. First you walk Wyrmscar Rift and speak your mind over the white fire.
[portrait: SIGRUN, deadpan] Tomorrow at sunrise. Tonight you sit down and eat warm flatbread — you look like a starving Trapinch's leftovers.
V140 = 1.
```
- **Wyrmrest Sidequests & Bonds (`16_SIDEQUESTS_AND_BONDS.md`):**
  - **`AS_DRAGONSWORN`:** Prove your composure to Wyrmrest's three elder roost-keepers (`Lv 87–88` dragon trials) who refuse to abandon the citadel during Hrothgar's war.
  - **`PD_SALAMENCE_WING` *(Pokédex Lore Quest)*:** On the lower aerie ledge, a bruised wild **Bagon** keeps leaping toward the red sky (*Pokédex: dreams so fiercely of flying that its cells eventually reshape into wings*). Guiding it to watch a wild Salamence glide safely across the updraft earns a **Dragon Fang** and a quiet nod from Sigrun.

### Wyrmrest Parapet (`460`) — **`CB_ILSA_SIGRUN_1` (Following Up Ch13's Lucent Hallway Clash)**
```
[On the wind-scoured eastern parapet overlooking empty roosts, Sigrun stands folding a crisp white Gale Post courier slip along the same crease three times. Seeing your shadow on the stone, she tucks the paper quickly into her dragonhide cuff.]
[portrait: SIGRUN, neutral] Quiet boots. Good habit — terrible for my blood pressure.
[name: Sigrun] Before you ask: courier from Lucent. Provost Ilsa Marr.
[Sigrun leans her forearms on the warm basalt wall, staring out toward Antumbra's pale horizon with a wry, tight half-smile.]
[portrait: SIGRUN, sad] Back in Lucent's hallway after the Tribunal, she pinned me to a pillar with her eyes and told me: "He taught you how to hold a Dragon; he taught me how to shut a door."
[name: Sigrun] Didn't even blink when she said it. I've taken Dragon Claws to the ribs that left cleaner bruises.
[She taps the tucked note at her cuff, shaking her head almost fondly.]
[portrait: SIGRUN, neutral] Today she sends two lines by Corviknight express — reads like a tax invoice:
[name: Sigrun] "If you fly into your father's war, bring yourself back whole. He doesn't have enough left to lose you too."
[portrait: SIGRUN, deadpan] Valen's daughter writes like an accounting ledger and swings like a Hatterene... and somehow she still makes me feel like the reckless younger sister.
[name: Sigrun] Keep walking, \PN. Don't mention I read it twice.
```
- **Hangout (`V140 >= 1`):** Sigrun on the Wyrmrest wall (*Weights and Measures*).

### Comedy Scene Ch19 — **`"Weighed"`** (`15_COMEDY.md` §4, Wall at Dusk, `V140 == 1 → 2`)
```
[portrait: SIGRUN, neutral] Dragons don't let anyone past Wyrmrest they haven't weighed.
[Her colossal Salamence sniffs your coat once, huffs warm embers past your ear — then settles solidly, affectionately right on top of you!]
[portrait: SIGRUN, deadpan] He's weighing you.
> Help.
[portrait: SIGRUN, deadpan] It's a thorough process. Don't wriggle — he'll start over.
[portrait: SIGRUN, smug] He says you're light. Says "eat flatbread." Never said that to a challenger before.
[portrait: SIGRUN, neutral] Neither have I, for what it's worth. Eat something warm tonight. Sleep — the Rift doesn't care if you're exhausted.
[name: Sigrun] I do, a little. Tell anyone and I'll drop you in the hot springs.
V140 = 2.
```

---

## Map 462 — Wyrmrest Citadel, the Rider Stairs: **Ilsa's Letter** *(Voice-Polished — story weak-spot fix #4, design/STORY_WEAK_SPOTS.md)*
```
[SIGRUN takes the slim grey-wax packet from your hand — not the quick Corviknight courier slip from the parapet, but the real letter Ilsa couldn't trust to the post. Seeing Lucent's plain wax, Sigrun goes stone-still.]
[portrait: SIGRUN, neutral] Lucent wax. Sent by your hand because she knew I'd feed anything from the post straight to the brazier.
[She cracks the seal with one thumbnail anyway. Reads it once, fast. Reads it a second time, much slower.]
[portrait: SIGRUN, sad] Writes the exact way she talks. Too fast, too neat, and only the parts that sting.
[She folds the sheet twice along the crease and slides it inside her dragonhide breastplate, flat over her ribs.]
[portrait: SIGRUN, neutral] Tell her — no. Leave it. I'll answer her myself once the fire's done with us.
```

## Maps 864/865 — Wyrmscar Rift: **Sigrun's Confession & The Oath** (`V140 == 2 → 3`, `S153` — Key Event 1)
A canyon of red glass and ancient dragon-ribs (`864 :CAVE → 865 :DRAGONS_DEN`). 2 Dragon Tamers (`Lv 88`: Riders Hjal & Ama). **Glassfall Sliver #4** glints inside an old dragon hoard.
```
[Halfway down the canyon beside a cold ancient roost, Sigrun slows her long stride without turning around. Her boots crunch over red volcanic glass.]
[portrait: SIGRUN, neutral] Sovereign Valen started training me to be his heir the summer I turned twenty-two. Did anyone tell you that?
[name: Sigrun] Six years of drills on Crownhaven's windward wall. Every morning before dawn, my knuckles splitting while he taught me how to stay standing when a whole council screams at you.
[name: Sigrun] I was going to wear that Crown. I had already picked which coat I'd bury my dragonhide under.
[portrait: SIGRUN, sad] Then two winters ago he stripped off his left glove in front of me, showed me the crystal creeping past his elbow, and told me my body would crack before the first decade was out.
[name: Sigrun] And do you know the first thing I felt, \PN? Not grief. Not fury at Ilsa's father for lying to the continent.
[portrait: SIGRUN, angry] Relief. Warm, cowardly relief straight down to my boots.
[portrait: SIGRUN, sad] For two whole years I watched Valen scour every port and census roll looking for an Unimprinted child — and I kept my mouth shut because if he found you, it meant not me.
[She turns squarely to face you, scar catching the white glow rising from the canyon floor ahead.]
[portrait: SIGRUN, neutral] I owed you that ugly little truth before you stand over Ashkaar's fire and swear yours. Come on.
```

### **The Draco Brazier (`CHOICE :ch19_oath` & `GO_LIARS_PYRE`)**
```
[At the Rift's cathedral heart roars a towering brazier of blinding white flame beneath the empty Draco Plate niche. Your foreign Starter steps softly out from behind your ankle, ears lifted toward the heat without flinching.]
[At the back edge of the gathered riders, out of the firelight, stands a solitary figure in Lucent wool with white earmuffs hanging loose at her throat: ILSA MARR. She never steps closer. She stays for the entire oath, and when Sigrun rises from the knee, Ilsa is the first to look away — and the only face in the canyon Sigrun looks for.]
[portrait: SIGRUN, neutral] No speeches, no Accord polish. Say aloud what you mean to do with the Plates at Crownhaven.
[name: Sigrun] In Ashkaar, the white fire is our oldest court. Reshiram's breath doesn't care how noble your voice sounds — it only knows whether your chest believes your tongue.
> "I'm going to give them back." (return)
  Script: pf_choose(:ch19_oath, :return)   # SIGRUN +3, RES +2
  \pf[PLAYER,neutral] I'm going to give them back. All eighteen of them.
> "I'm going to keep them safe, whatever it costs." (keep)
  Script: pf_choose(:ch19_oath, :keep)     # SIGRUN -1 (costs Sigrun's Ch21 Consent!), VALEN +3
  \pf[PLAYER,neutral] I'm going to keep them safe, whatever it costs.
> "I'm going to find out with my eyes open." (open)
  Script: pf_choose(:ch19_oath, :open)     # SIGRUN +2, RES +1
  \pf[PLAYER,neutral] I don't know the ending yet — I'm going to find out with my eyes open.
> [if resonance <= -2] "I'm going to end it. All of it." (ruin)
  Script: pf_choose(:ch19_oath, :ruin)     # SIGRUN -3, RES -3
  \pf[PLAYER,angry] I'm going to end it. All of it.
  [Sigrun's bare hand snaps straight to Salamence's Poké Ball — then slowly uncurls as the white flame stays calm and straight.]
  [portrait: SIGRUN, shocked] ...The fire didn't snap red. You meant every cold word of that.
  [portrait: SIGRUN, neutral] Fine. Walk back up to my Weighing Hall. Let's see how heavy an oath like that is.
> "Whatever you want to hear."   ☠ GO_LIARS_PYRE (2-step warning!)
  \pf[PLAYER,neutral] Whatever you want to hear.
  [CRACK! The white fire violently turns jagged crimson; volcanic ribs shudder overhead as your Starter leaps back with a panicked cry!]
  [portrait: SIGRUN, shocked] Take that back! Right now — you idiot, the fire heard you!
  WARNING: The white flame has turned crimson. Ashkaar burns liars.
  [portrait: SIGRUN, angry] Say true, or shut your mouth!
  > Take it back.
    [You pull back a breath and recant; the crimson glare cools reluctantly back to pure white.]
    [portrait: SIGRUN, neutral] ...Good. Shake off the soot and try again. Speak like it's listening, because it is.
    [Returns to oath choices.]
  > I said what I said.
    \pf[PLAYER,neutral] I said what I said.
    [A roaring pillar of white-red flame erupts straight out of the brazier to a deafening distant cry of Reshiram!]
    Script: Prismfall.game_over(:GO_LIARS_PYRE)
    # Epitaph: "Ashkaar burns liars. The dragons remember it even when men forget."
[on :return / :keep / :open]
  [The white flame bends gently toward you like wind over wheat — warming your Starter's coat without singeing a hair — then flares skyward in a silent column! Miles to the west, deep inside Cindervault's Light Stone, a resonant pulse answers!]
  [portrait: SIGRUN, neutral] ...It heard you. Clean through the bone.
  [portrait: SIGRUN, smug] Come up to the Weighing Hall, seventeen-sealer. Earn the last badge before the whole western horizon catches fire.
Switch S153 CH19_OATH_SPOKEN = ON. V140 = 3.
```

---

## Maps 470–475 — **GYM 18: Sigrun Ashfall** (`Dragon`, `:DRAGONS_DEN` · Fought AT Cap `90` → UNLOCKS `95`!)
The Weighing Hall (`470` Gate → `471` Wyrm's Spine → `472` Statue Court → `473` Hoard Scales → `474` Warden Arena → `475` optional Weighing of the Heir Mastery). Gym trainers (6): Cool Trainers ×4, Ace Trainers ×2 (`Lv 87–89`).

### Map 474 — **Warden Arena (`V140 == 3 → 4`)**
```
[A volcanic stone amphitheater open to the red mountain sky. Heat shimmers off ancient brass scales carved into the floor. Sigrun stands bareheaded, red braid whipping in the thermal wind, six Poké Balls already lined along her belt.]
[portrait: SIGRUN, neutral] Seventeen Wardens put their seals on your hip — Kaito's promise, Dorian's stage, Juno's garden, Celestine's song.
[name: Sigrun] Now comes the part where we find out if those eighteen seals hold when the roof rips off the sky!
[portrait: SIGRUN, angry] I held back for two years waiting to see if Valen was right about you! Not one inch today!
[name: Sigrun] Show me you can stand upright when a dragon stops playing polite!
BATTLE: Prismfall.gym_battle(18)
# Full 6-Mon Dragon-Lord Team on :DRAGONS_DEN (Fought AT Cap 90 — LOCKED):
#   Flygon (87) · Dragapult (88) · Haxorus (88) · Kommo-o (89) · Baxcalibur (89)
#   Ace: Mega Salamence (90)
```
- **Mega Evolution Bark (`Mega Salamence`):** `[bubble: SIGRUN, smug, sparkle] "Weighed and tested! Let's see if your knees buckle!"`
- **Win:**
```
[Mega Salamence lands with a thunderous flap, reverts out of Mega light, and bumps its broad snout affectionately against Sigrun's cheek. Sigrun presses her hands to her knees, breathing hard — and suddenly laughs out loud, a bright, startled sound nobody in Wyrmrest has heard in years.]
[portrait: SIGRUN, happy] Ha! There it is! You didn't budge a single inch!
[name: Sigrun] Eighteen seals, \PN! Every last road in Velmora walked and earned!
[portrait: SIGRUN, neutral] Take the Drake Seal. You've got your ticket to Crownhaven's Ring — and for the record, Valen was right about you.
RECEIVE: DRAKE SEAL (Badge 18 — ALL 18 BADGES EARNED!).
SYSTEM: FESTIVAL OF CHAMPIONS LEVEL CAP UNLOCKED — PLAYER CAP RAISED TO 95!
RECEIVE: TM DRACO METEOR.
V140 = 4.
```

---

## Wyrmrest Gate: **Word from the Front & Night Flight** (`V140 == 4 → 6`)
*(STRICT NO-JOKES ZONE begins here through the entire Glass Dunes War & Truce!)*
```
[Outside the Weighing Hall at dusk, a smoke-streaked Ashkaar courier skids hard off an exhausted, panting Flygon — grabbing the stone gatepost to stay upright.]
[name: Ashkaar Rider] Lady Sigrun! Western dunes — the Truce Line just broke!
[if :war_legend != :neither]
  [name: Ashkaar Rider] Kyogre tore clean out of Lake Rime's Ice Vault before sundown!
  [name: Ashkaar Rider] It's dragging a whole grey shelf of the Northern Sea straight across the Rimed Sands!
  [name: Ashkaar Rider] And Dominar Hrothgar marched out of Siege Camp carrying Brann's Light Stone on his saddle!
  [name: Ashkaar Rider] He shouted to the wings: "If truth's white fire won't ride to me, I'll carry it into the tide myself!"
[else]
  [name: Ashkaar Rider] Both hosts broke camp at dusk onto the open Rimed Sands!
  [name: Ashkaar Rider] Isenmar's Mamoswine glacier-sledges and Ashkaar's dragon-wings collide at first light — with two thousand refugees still pinned along the Dry Tide!
[Every trace of Sigrun's smile vanishes. She whistles once; Salamence sweeps down beside the arch, wings flared wide.]
[portrait: SIGRUN, angry] Get that Flygon to the warm spring and pull every healer off roost duty!
[She vaults cleanly onto Salamence's harness and reaches one bare hand straight down to you.]
[portrait: SIGRUN, neutral] Climb on, eighteen-sealer!
[name: Sigrun] You swore your truth by Ashkaar's fire ten minutes ago. Now let's prove what it's worth in the open!
V140 = 5.
```

### Map 930 — Bone-Carters' Camp on the Dry Tide at Dawn (`V140 == 5 → 6`)
```
[anim: night stars rushing past Salamence's crimson wings; dawn breaking violent crimson and silver-grey over Ossaria's dunes]
[The Bone-Carters' white canvas banner snaps hard over the Dry Tide ridge. Directly below, two Pokémon hosts lock across shifting sand: westward, Isenmar's Mamoswine glacier-sledges, Avalugg ice-barges, and Cryogonal storm-weavers glow cold cyan beneath a roaring wall of rain while Lapras project shimmering Safeguard domes over shivering medics; eastward, Ashkaar's Salamence, Flygon, and Hydreigon wings bank above glowing Flame-Plate ember-crystals while Audino sprint between collapsed tents firing desperate Heal Pulses!]
[if :war_legend != :neither]
  [Beyond the Rimed Sands, an impossible shelf of dark ocean rolls straight over desert dunes — carrying Primal Kyogre's looming, lightning-veined blue silhouette!]
[Old Elder Ossa steps beside the white flag, gripping a bone staff as wind whips her desert cloak.]
[name: Elder Ossa] Two foreign kings leased our sand, dug trenches through our ancestors' graves, and left Ossarian tents caught in the middle.
[name: Elder Ossa] The Bone-Carters bury whoever falls on this plain, dragonhide or fur.
[name: Elder Ossa] Today I would greatly prefer writing fewer names in the ledger, child.
[Sigrun swings off Salamence beside you, looking out over her father's red banners with a hard, clenched jaw.]
[portrait: SIGRUN, neutral] Look down there, \PN. Those are my cousins on those Flygon. My father's wing.
[name: Sigrun] I am Ashkaar — I fly with my blood unless you give me a better line to hold.
[portrait: SIGRUN, sad] Give me a reason, Champion of Eighteen. Tell me where we stand.
```
- **Sidequest Hook — `SQ_WAR_MEDIC_EVAC` (`930` before advancing!):** Help a trapped caravan-medic and their bruised **Audino** (`Heal Pulse`) clear a safe ridge corridor beside two sheltering **Lapras** (`Safeguard`) so wounded partner Pokémon and refugees from both camps reach the Bone-Carters' banner before the vanguard charges (`HYPERPOTION x5`, `+1 War Trust`)!

### **MAJOR CHOICE `:war_climax`**
```
> Stand between both hosts. (stand_between)
  Script: pf_choose(:war_climax, :stand_between)   # RES +2, ACCORD +1; WAR_STOPPED if WAR_TRUST >= 4!
  \pf[PLAYER,neutral] Neither banner. We stand in the middle and hold both lines off the tents.
  [portrait: SIGRUN, shocked] ...Between a glacier charge and thirty dragons?
  [Sigrun stares at you, then lets out one sharp, fierce grin as Salamence roars beside your foreign Starter.]
  [portrait: SIGRUN, neutral] Fine. Most reckless thing anyone's asked me all year.
  [name: Sigrun] Then I stand in the middle right beside you. Let Father disown me in front of both armies.
> Back Ashkaar's Dragon-Wings. (back_ashkaar)
  Script: pf_choose(:war_climax, :back_ashkaar)    # SIGRUN +2, MARISOL -4, RES -1
  [portrait: SIGRUN, neutral] Then fly on my wing and break Isenmar's frost-horns fast — fewer dead if it ends quick. Stay close.
> Back Isenmar's Glacier-Hosts. (back_isenmar)
  Script: pf_choose(:war_climax, :back_isenmar)    # MARISOL +3, SIGRUN -4, RES -1
  [portrait: SIGRUN, sad] ...I won't lie and say that doesn't sting.
  [name: Sigrun] Go down to Marisol's line, then. If we meet across the glass — we meet honest.
V140 = 6.
```

---

## Wyrmrest Gate: **A Message from Verdance** *(Voice-Polished — story weak-spot fix #2, design/STORY_WEAK_SPOTS.md)*
```
[At Wyrmrest's cold stone arch, your Center Circular chirps once. JUNO — wind rustling the Bride Tree behind her voice.]
[portrait: JUNO, sad] Kestrel stood outside Verdance's gate last night. Over an hour. Never touched the latch.
[name: Juno] He held that blossom between his fingers the whole time. Still white, not a crease on the petals.
[portrait: JUNO, neutral] Don't do anything heroic on those dunes, \PN. Just come back in one piece. Both of you.
```

## Maps 920, 924 & 925 — **The Vanguard Lines & Partner Tag Battle** (`V140 == 6 → 7`)
*(100% Pokémon-native vanguard clashes — `Lv 90–92`, Player Cap `95`!)*
- **`:stand_between` (`925` The Steamline, `:BLEED`):** Two single vanguard clashes (`Isenmar Trench-Scout Ulfa` & `Ashkaar Soldier Garrok`, `Lv 90`) as partner Pokémon shield retreating medics, then Tag Battle **PC + Sigrun** (`pbRegisterPartner(:LEADER_SIGRUN, "Sigrun", 19)`) vs. **Thane's Hirdman Styr + Ember-Rider Kessa** (`Lv 91–92`) on `:BLEED`!
  - `[portrait: SIGRUN, smug] Look at that — first thing Ashkaar and Isenmar agreed on in three months, and it's yelling at us! Hold the ridge, \PN!`
- **`:back_ashkaar` (`920` Rimed Sands, `:FROZEN_LAKE`):** Two trench fights (`Ulfa` & `Bersi`, `Lv 90`), then Tag Battle **PC + Sigrun** vs. **Hirdmen Hjalmar + Torunn** (`Lv 91–92`).
- **`:back_isenmar` (`924` Siege Camp, `:DESERT`):** Two earthwork fights (`Garrok` & `Senna`, `Lv 90`), then Tag Battle **PC + Marisol** (`pbRegisterPartner(:LEADER_MARISOL, "Marisol", 19)`) vs. **Ember-Riders Vharn + Ashild** (`Lv 91–92`).
  - `[portrait: MARISOL, angry] My sailors aren't dying in a desert for Thane Eirik's pride or Hrothgar's! Gyarados — break their vanguard clean!`
- `[WIN: sets pfm(:war_partner_done) and V140 = 7.]`

---

## Map 926 — **THE BATTLE OF THE GLASS DUNES (`WAR-1`, `V140 == 7 → 9`, `S154` — Key Event 2)**
*(Cutscene **`WAR-1`** from `story/13_CUTSCENES.md` §11!)*
- **If `:war_legend != :neither`:** `WAR-1` Shots 1–5 play as **Primal Kyogre's `Origin Pulse`** sweeps out of the flooded western basin and **Reshiram's `Blue Flare`** — bursting straight out of Hrothgar's Light Stone in answer to your spoken oath! — slams down from the red clouds! Across the dunes, **Isenmar Lapras and Ashkaar Flygon** break off attacking each other to throw protective wings and Ice Barriers over fallen trainers as wet sand fuses instantly into miles of blinding, singing **rainbow glass** (`:DESERT → :WATER_SURFACE → :GLASS_DUNES`)!
  ```
  [if :back_ashkaar]
    [Kyogre surges sky-high out of its flood-sea, sapphire runes blazing as Origin Pulse roars straight toward Ashkaar's grounded riders! Your Starter leaps ahead beside Sigrun's Salamence to draw its gaze away from the triage tents!]
    BATTLE: Prismfall::Bosses.wild_battle(:KYOGRE_GLASS_DUNES)
    # Lv 92–93, 3 Bars; :DESERT → :WATER_SURFACE → :GLASS_DUNES; :catch => false!
  [else]
    [Reshiram unfolds immense blinding-white wings overhead, turbines blazing indigo as Blue Flare arcs straight down toward Isenmar's trapped glacier-sledges! Your Starter plants its paws on the singing glass beside you, roaring up into the white heat to shield the refugees!]
    BATTLE: Prismfall::Bosses.wild_battle(:RESHIRAM_GLASS_DUNES)
    # Lv 92–93, 3 Bars; :DESERT → :WATER_SURFACE → :GLASS_DUNES; :catch => false!
  Switch S154 CH19_RESHIRAM_DONE = ON.
  ```
- **If `:war_legend == :neither`:** `WAR-1` (`legends: false` variant!) stages a fierce Warden-Ace showdown between **Sigrun's Mega Salamence** and **Anja's Mamoswine / Marisol's Gyarados** across the dry dunes while both hosts watch (`Reshiram` wakes at Wyrmscar Rift in `V140 = 11` below!).
- **`WAR-1` Climax & Outcome Resolution (`Shots 9–15`):**
  - **`WAR_STOPPED` (`stand_between` + `WAR_TRUST >= 4`):** You walk alone onto the singing rainbow glass between the two roaring titans with your foreign Starter pacing calmly at your heel! Your colorless Legend shard flares pure white; both beams desaturate and dissolve into cool falling snow! Kyogre slowly pulls its flood-sea back toward the northern coast; Reshiram dips its luminous white head once toward you and Sigrun before banking north toward Crownhaven!
  - **`WAR_BOTH_BROKEN` (`stand_between` without earned Trust):** Neither army halts; the clash detonates across both front lines, glassing both vanguards upright; both kingdoms forfeit their second Festival seat.
  - **`WAR_ASHKAAR_WON` / `WAR_ISENMAR_WON`:** The defeated host pulls back behind Skaldfast or Siege Camp earthworks and forfeits a Festival seat; the opposing Warden remembers which side you took in Ch21!

### **The Truce, Meridian's Calibration & The 18-Badge Chord (`V140 == 8 → 9`)**
```
[White steam curls lazily off miles of fused rainbow glass. In the silent center of the plain stand you, your panting Starter, Sigrun beside a soot-dusted Salamence, and [if :war_prisoner != :leave] Anja [else] Marisol.]
[portrait: SIGRUN, neutral] Enough! Every rider, hold formation — Reshiram has flown north!
[name: Sigrun] Look down at the glass under your boots! Nobody won a single inch this morning that the dead would bother to claim!
[if :war_prisoner != :leave]
  [Anja Sorrel steps forward in her scorched Mamoswine-hide coat, frost melting off her braids, glaring straight at both commanders.]
  [portrait: ANJA, angry] She's right — and it hurts my northern teeth to admit an Ashkaar dragon-lord beat me to saying it!
  [portrait: ANJA, neutral] Settle this at Crownhaven! By the Champion's Boon! Both crowns, one table, zero dead kids on Ossarian sand!
  [name: Anja] And I'll count the Accord votes myself. You all know I'm good at counting.
[else]
  [Marisol Reyes strides onto the glass beside her steaming Gyarados, jaw set hard.]
  [portrait: MARISOL, angry] She's right! Hold your frost-horns, Isenmar!
  [portrait: MARISOL, sad] Settle it at Crownhaven by the Boon — I'm sick to death of burying Ebbmouth sailors in a desert they never asked to see!
[Across the shimmering plain, Isenmar's glacier-hosts lower their Frost-Plate horns and Ashkaar's dragon-wings fold back toward their banners. Medics from both camps step cautiously onto the cooling glass together.]
[SFX: Urgent radio crackle from your satchel! Professor Larch's voice bursts through, breathless with pure fury.]
[name: Larch (radio)] Child! \PN — drop everything and look up at the sandstone mesa behind Ashkaar's camp!
[You shade your eyes toward Map 929 Observers' Mesa. High on the cliff rim, Dr. Percival Quent beams happily through brass binoculars as three Meridian technicians rapidly fold golden telemetry tripods into travel cases!]
[name: Quent (distant)] Oh, magnificent! Peak dual-legend resonance right over eighteen seals — simply lovely!
[name: Larch (radio)] Do you see those tripods?! That wasn't a battle to Aurelian Voss!
[name: Larch (radio)] He sold Synchro-Collars to both camps just to run a live stress-calibration on your badge case!

[THE 18-BADGE CHORD — PLAY SE: PF_Badge_Chord_18.ogg!]
[Standing on the cooling rainbow glass, your badge case shudders warm against your hip. All eighteen Warden seals ignite together in one pure, ascending crystalline chord — rolling out across the silent plain straight toward Crownhaven's peaks!]
[if :ch14_telemetry == :leave]
  [High above Observers' Mesa, a white Meridian airship banks instantly north at full throttle toward Crownhaven.]
  [name: Larch (radio)] Blast it — his receiver caught every single note clean! Be ready when you hit the caldera!
[if :ch14_telemetry == :sabotage]
  [Larch's radio crackles with a sudden, ferocious, triumphant cackle!]
  [name: Larch (radio)] ...HA! He bought it! Every single one of those eighteen tones went straight up to his ship a quarter-tone flat!
  [name: Larch (radio)] Aurelian just tuned every lock in Crownhaven's Prism Arena to a wrong note! Bless your steady hands, child!
[if :ch14_telemetry == :destroy]
  [The eighteen luminous tones ring out across the rainbow glass pure, clear, and completely unmonitored — belonging to nobody in Velmora except you.]
  [name: Larch (radio)] Clean air! Not a whisper went up to that ship! Come north, \PN — Crownhaven is waiting!
V140 = 9.
```
- **Post-Truce Quests & Hangouts:**
  - **`OS_GLASS_NECROPOLIS` (Zainab, `926`):** Record ten fallen names on the new glass plain for Ossaria's tomb-law registry; reward **Cufant "Patience"** (`Lv 58`, Sheer Force).
  - **Hangouts:** Marisol at Rimed Sands (`920`) and Anja at Siege Camp's well (`924`, if freed).

---

## Map 928 — Command Pavilion: **Dominar Hrothgar (`:ch19_dominar`) & Armistice (`:war_terms`)** (`V140 == 9 → 11`)
```
[Inside the soot-stained Command Pavilion burns a white oath-brazier beside the empty cradle-cloth on Dominar Hrothgar's war map. Sixty-four-year-old Hrothgar Ashfall stands tall in a scorched crimson coat, one burnt palm wrapped in fresh linen where Reshiram's stone cracked open.]
[portrait: HROTHGAR, neutral] My own daughter flew a fifteen-year-old outsider straight down into the throat of my war — and somehow neither of you burned.
[name: Dominar Hrothgar] Speak plainly, Unimprinted. The white fire is lit on my table; waste my time with Accord politeness and I'll toss you out the flap.
[portrait: HROTHGAR, angry] Aurelian Voss leased Ossaria's sand behind my back, sold collared rigs to Eirik's sledges AND my own quartermasters, and sat on a hill taking notes while our riders bled!
[name: Dominar Hrothgar] Give me one honest reason why Ashkaar's wings should fly FOR Crownhaven instead of flying straight over Zenith and turning Meridian Spire to slag!
```
- **`:ch19_dominar` Resolution:** Succeeds if (`:ch9_lightstone == :wyrmrest` AND carrying `ARBITER BLUEPRINTS` or `LARCH PAPERS`) OR `bond(:SIGRUN) >= 4` *(and Isenmar didn't win without mercy)*:
  ```
  [if swayed]
    [The red tent flap parts. Sigrun steps quietly beside your shoulder, meeting her father's scarred glare without flinching a millimeter.]
    [portrait: SIGRUN, neutral] Because burning Zenith's foundry workers won't unchain a single dragon, Father.
    [name: Sigrun] I weighed them in Wyrmrest. I stood with them on the glass. They are true. Fly north.
    [Hrothgar studies his daughter's face for three long heartbeats — seeing not a disobedient child, but the Warden of Wyrmrest standing taller than him. His shoulders drop an inch.]
    [portrait: HROTHGAR, neutral] ...When did you learn to look at me like your mother did?
    [portrait: HROTHGAR, angry] Hear me, Unimprinted: if a merchant-lord means to put a god in Meridian chains at Crownhaven, then dragons break chains!
    [name: Dominar Hrothgar] Not for Valen. Not for Hollis's clerks. For the white fire — my wings fly north!
    Script: pf_choose(:ch19_dominar, :swayed)   # DOMINAR_SWAYED = true!
  [else]
    [portrait: HROTHGAR, neutral] Bold words, kid — and clean over the flame. Still, my riders have bled enough for southern politics. After the truce, Ashkaar flies home.
    Script: pf_choose(:ch19_dominar, :failed)
  ```
- **Armistice (`:war_terms`, ONLY if one side won — Skaldfast Great Hall):**
  ```
  [Skaldfast's long oak table. Thane Eirik Sorrel and Dominar Hrothgar glare across a parchment map like two cornered Ursaluna. Seated comfortably and completely uninvited at the foot of the table sits Prince-Elector Idris Kassan of Ossaria, casually spitting date pits into a silver saucer.]
  [portrait: KASSAN, smug] Don't mind me, gentlemen! Carry on glaring — I simply thought I'd mention that nobody signs an armistice over *my* freshly glassed desert without checking my rental invoice first.
  [name: Thane Eirik] Stay out of northern honor, Kassan! Unimprinted — you tipped the plain. Name the armistice terms!
  > Mercy — both hosts vacate Ossaria cleanly with zero tributes. (mercy)       # RES +2
  > Reparations — Kassan bills both crowns to rebuild Duneholt's caravans. (reparations)  # ACCORD +1
  > Occupation — let the victor garrison the western dunes. (occupation)        # RES -2 (sets WAR_OCCUPATION — poisons Homecoming unless lifted by Boon!)
  ```
- **If `:war_legend == :neither` (`V140 == 10 → 11`):** Back at Wyrmscar Rift-shrine, Brann's Light Stone cracks open in blinding white flame! Battle **`:RESHIRAM_WYRMREST`** (`Lv 92–93`, 3 Bars, `:DRAGONS_DEN`, `:catch => false`, sets `S154 = ON`).
- **Reshiram's Bow (Every Path):**
  ```
  [Before lifting north, Reshiram descends calmly across the red crags in a hush of warm white feathers. The immense Dragon of Truth lowers its luminous brow to rest gently against Sigrun's dragonhide shoulder for one quiet heartbeat — then launches skyward toward Crownhaven's peaks.]
  [Sigrun stares down at her raised hand, her blunt composure entirely undone for one rare second.]
  [portrait: SIGRUN, sad] ...It answered the truth you spoke over the brazier.
  [portrait: SIGRUN, happy] Guess I owe you a flight to Crownhaven, eighteen-sealer. Don't make me regret voting for you.
  ```
- **Optional Sidequest `AS_LIGHT_STONE_HOME`:** Walk the empty cradle-cloth back down Wyrmscar Rift truthfully for the **Dragon Scale**.

---

## Maps 868, 892, 880–893 & 884–888 — **The Road to Crownhaven** (`V140 == 11 → 13`)
- **Rainbow Scar (`868`, `:RAINBOW`):** All eighteen Imprints bleed together into luminous light, tinting your sprite sequentially through all 18 colors! **Glassfall Sliver #5** gleams at center.
- **Dominar's Toll (`892`):** Pass-Guard **Orrin** (`Lv 92`: Pyroar, Tyrantrum, Archaludon, Charizard — *"An old Ashkaar toll. Always a battle."*). Salutes afterward if `DOMINAR_SWAYED`.
- **Pilgrim Pass (`880`), Pilgrim's Rest (`890`) & Coronation Road (`893`):** Festival crowds, bunting in eighteen hues, and a Saltmere wagon loaded with suspiciously painted wooden chains!
  ```
  [Map 890 — Pilgrim's Rest inn porch. Captain Edda nurses a tin mug beside a wooden theatre crate marked "STRICTLY NOT BANNED — D. PELL." A nervous Saltmere road-hand quickly throws a tarp over a gleaming crimson velvet cloak.]
  [name: Saltmere Road-Hand] Nothing to see here, champion! Just... uh... completely Accord-approved festival drapery! Master Dorian says meet him in Basilica Square on Day Five — and bring tissues!
  [portrait: EDDA, happy] Ha! Dorian's about to give Chancellor Hollis an aneurysm in front of forty thousand people, and I've got front-row seats!
  [portrait: EDDA, neutral] Sit down a minute, sprog. You didn't think I'd miss watching you climb the last stair, did you?
  [name: Edda] Got a very long-odds bet riding on you walking back off that mountain on your own two feet. Drink your soup — Crownhaven's air is thin.
  ```
  - 3 trainers (`Lv 91–92`: Pilgrim Ennis, Ace Trainer Corinne, Festival Hopeful Dane).
- **Final Approach (`V140 == 12 → 13`):**
  - **Sovereign's Ascent (`884–886`, if `standing(:ACCORD) >= 4` or `ROYAL WRIT`):** Processional stair with Wardguard banners (*"Mind the forty-third step, champion — it's been loose three hundred years and nobody dares fix it."*).
  - **Glassfall Scar (`888`, otherwise):** Edda's smugglers guide you through roped-off Lower Crownhaven past the forty AF 290 Fixed statues — ending at a clean, untouched **child-sized space** on the flagstones where five-year-old you once stood when Morwen threw herself in front of the light. `[Your Starter sniffs the stone quietly, pressing its side against your knee. You are too tall to fit inside the outline anymore. You step into it anyway.]`

### Chapter Close — **Crownhaven's Gate (`V140 == 12 → 13`)**
```
[High above a sunlit sea of clouds shines Crownhaven — white stone, chiming bells, and at the caldera's heart rises the eighteen-sided Meridian Prism Arena, blazing gold and crystal. Far beneath its polished flagstones wait eighteen locks.]
V140 = 13. Variable V102 STORY_CHAPTER = 20.
CHAPTER CARD: Chapter 20, "The Festival of Champions".
QUEST LOG: "Eighteen Roads" — Complete! (18/18 Seals · Player Cap 95!)
QUEST LOG: "The Festival of Champions" — Seven days in Crownhaven. Valen awaits.
```

---

## Event, Sidequest & Roster Checklist (Chapter 19)
- **All 5 Sidequests (`16_SIDEQUESTS_AND_BONDS.md`) + War Quests Hooked:** `NA_MEMORY_KATA`, `AS_DRAGONSWORN` (`460`), `CB_ILSA_SIGRUN_1` (`460`), `PD_SALAMENCE_WING` (`460`), `SQ_WAR_MEDIC_EVAC` (`930`), plus `OS_GLASS_NECROPOLIS` (`926`) & `AS_LIGHT_STONE_HOME` (`865`).
- **Glassfall Slivers (5):** `860` last lantern · `870` Thornwatch bell · `872` Wyrmspine spring · `865` Rift hoard · `868` Rainbow Scar heart.
- **EventMons (3):** **Goomy "Puddle"** (`Lv 55`, `861`), **Turtonator "Ember"** (`Lv 86`, `872`), **Cufant "Patience"** (`Lv 58`, `OS_GLASS_NECROPOLIS`).
- **Trainers (20, Lv 85–92, Standard baseline):** `860` (2), `861` (3), `870` (1 + opt. Brome), `872` (3), `864` (2), `880/893` (3), Gym 18 (6).
- **Major / Boss Fights (Cap `90 → Festival Cap 95`!):** **Gym 18 Sigrun Ashfall** (`Lv 87–90`, Full 6-Mon, Mega Salamence 90 → **Drake Seal unlocks Cap `95`!**), War Lines Gauntlet & Partner Tag Battle (`Lv 90–92`), Multi-Bar **Reshiram / Kyogre** (`Lv 92–93`, 3 Bars), Dominar's Toll Orrin (`Lv 92`).
