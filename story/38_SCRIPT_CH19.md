# Script: Chapter 19 — "Glass & Fire" (Wyrmrest Citadel, Gym 18 Sigrun Ashfall, Awakening Reshiram, Battle of the Glass Dunes & The 18-Tone Chord)

> **Final playable script** for Chapter 19 (**Act V — Sovereign**, 2026-12-07 Story Reboot).
> **Maps:** The Truce Road (`860` Gloamwood, `861` Thornwar Marches, `870` Thornwatch, `872` Wyrmspine), **Wyrmrest Citadel** (`460–462`, Gym 18 `470–475`, Wyrmscar Rift `864/865`), **The War Theatre** (`920` Rimed Sands, `924` Siege Camp, `925` Steamline, `926` The Glass Dunes, `928` Command Pavilion, `929` Observers' Mesa, `930` Bone-Carters' Camp), then `868` Rainbow Scar, `892` Dominar's Toll, `880/890/893` Pilgrim Road, `884–886` Sovereign's Ascent OR `888` Glassfall Scar → Crownhaven's Gate.
> **Player Level Cap:** **`90`** for Gym 18 Sigrun Ashfall → earning **Badge 18 (Drake Seal — ALL 18 BADGES!) UNLOCKS FESTIVAL CAP `95`!**
> **100% Pokémon-Native War Law (ZERO Mundane Weapons!):** Every clash on the Glass Dunes runs strictly through Pokémon, Moves, Fields, and Elemental Shards — **Isenmar's Ice/Sea Leviathan hosts** (`Mamoswine, Avalugg, Lapras, Walrein, Gyarados, Cryogonal` storm-weavers carrying **Never-Melt Ice / Frost-Plate Shards**) vs. **Ashkaar's Dragon-Rider wings** (`Salamence, Flygon, Haxorus, Dragapult, Hydreigon` bearing **Charcoal / Flame-Plate Ember-Crystals**), colliding beneath **Kyogre's `Origin Pulse`** and **Reshiram's `Blue Flare`** (`:DESERT → :WATER_SURFACE → :GLASS_DUNES`)!
> **Order:** Follows `story/37_SCRIPT_CH18.md`. Chapter 20 (`39_SCRIPT_CH20.md`, *"The Festival of Champions"*) follows.
> **Sources:** `08_ACT_V.md`, `14_WAR_AND_BLESSING.md` Part B, `13_CUTSCENES.md` (`WAR-1`), `10_CHOICES_ENDINGS.md` (`:ch19_oath`, `:ch19_dominar`, `:war_climax`, `:war_terms`, `GO_LIARS_PYRE`), `15_COMEDY.md` (Ch19 `"Weighed"`), `16_SIDEQUESTS_AND_BONDS.md` (`NA_MEMORY_KATA`, `AS_DRAGONSWORN`, `CB_ILSA_SIGRUN_1`, `PD_SALAMENCE_WING`, `SQ_WAR_MEDIC_EVAC`).

## Conventions
- **Portrait Cast (Multi-Expression `CAST`):** Sigrun, Dominar Hrothgar (`HROTHGAR`), Anja (if `:war_prisoner != :leave`), Marisol, Larch (radio), Edda, plus 1-portrait side cast: Prince-Elector Kassan (`KASSAN`), Dr. Quent (observing).
- **Plain `[name: X]`:** Gate-Guard, Dragon-Riders, Isenmar Trench-Scouts & Hirdmen, Ashkaar Ember-Riders, Thornwatch Captain Brome, Bone-Carters (Elder Ossa & Zainab), Wardguard Sergeant, route & gym trainers.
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
  - **Deserter Rain-Camp:** Gift **Goomy "Puddle"** (`Lv 55`, Hydration) from a runaway Isenmar scout: *"Followed me off the glacier. Likes the rain. Nice to travel with someone who does."*
  - 3 trainers (`Lv 85–86`: Hiker Old Corran, Ace Trainer Isolde, Ex-Rider Brann-no-relation).
- **Thornwatch (`870`):** Border watch-town with a hawthorn bell-tower (**Glassfall Sliver #2** behind the bell). Optional duel: **Watch-Captain Brome** (`Lv 87`: Bronzong, Brambleghast, Ferrothorn, Hydrapple "Windfall") + Bell-Ringer Mr. Peal (`Lv 86`).
- **The Wyrmspine (`872`, `:MOUNTAIN`):** Red volcanic ridges steaming with hot springs. Static **Turtonator "Ember"** (`Lv 86`, Shell Armor) naps beside **Glassfall Sliver #3**. 3 trainers (`Lv 86–87`: Dragon Tamer Ysra, Black Belt Master Ruo, Bird Keeper Kesh).
- *(Sidequest Note: Returning trainers can also finish **`NA_MEMORY_KATA`** in Nadir and **`AS_FORGE_REMEMBERS`** in Cindervault before the final push!)*

---

## Maps 460–462 — Wyrmrest Citadel: **The Last Gate** (`V140 == 0 → 2`)
```
(A red-cliff fortress-city echoing with empty dragon roosts — most riders already gone west to war. At the main arch, dragonhide guards bar the road until Sigrun Ashfall steps out onto the parapet beside her coiled Salamence.)
[name: Gate-Guard] Halt! By the Dominar's order, Wyrmrest is shut to Meridian cases!
[name: Gate-Guard] Say true or say nothing, Zenith runner!
[portrait: SIGRUN, neutral] (calm, carrying down the whole cliff) Open it.
[name: Gate-Guard] My lady, your father's edict —
[name: Sigrun] Wyrmrest is the last gate.
[name: Sigrun] Dragons never let anyone pass they haven't weighed.
[name: Sigrun] I do the weighing here. Not my father. Open the gate.
(The bronze doors swing wide. Sigrun drops cleanly from the ledge to stand before you.)
[portrait: SIGRUN, neutral] You don't challenge my hall yet.
[name: Sigrun] First you walk Wyrmscar Rift and speak your truth to the white fire.
[portrait: SIGRUN, deadpan] Tomorrow. Tonight you eat. You look like a Trapinch's scraps.
V140 = 1.
```
- **Wyrmrest Sidequests & Bonds (`16_SIDEQUESTS_AND_BONDS.md`):**
  - **`AS_DRAGONSWORN`:** Prove your composure to Wyrmrest's three elder roost-keepers (`Lv 87–88` dragon trials) who refuse to abandon the citadel during Hrothgar's war.
  - **`PD_SALAMENCE_WING` *(Pokédex Lore Quest)*:** On the lower aerie ledge, a bruised wild **Bagon** keeps leaping toward the red sky (*Pokédex: dreams so fiercely of flying that its cells eventually reshape into wings*). Guiding it to watch a wild Salamence glide safely across the updraft earns a **Dragon Fang** and a quiet smile from Sigrun.
  - **`CB_ILSA_SIGRUN_1` *(Ilsa ↔ Sigrun Bond Seed!)*:** On the parapet, Sigrun folds away a clipped Gale Post note from Provost Ilsa Marr (*"If you fly into your father's war, bring yourself back whole. He doesn't have enough left to lose you too."*). Sigrun mutters: *"Valen's daughter writes like an accounting ledger. ...Keep walking."* — seeding their Ch20 Night of Masques truce!
  - **Hangout (`V140 >= 1`):** Sigrun on the Wyrmrest wall (*Weights and Measures*).

### Comedy Scene Ch19 — **`"Weighed"`** (`15_COMEDY.md` §4, Wall at Dusk, `V140 == 1 → 2`)
```
[portrait: SIGRUN, neutral] Dragons don't let anyone past Wyrmrest they haven't weighed.
(Her colossal Salamence sniffs you once — then settles solidly, affectionately right on top of you!)
[portrait: SIGRUN, deadpan] He's weighing you.
> Help.
[portrait: SIGRUN, deadpan] It's a thorough process.
[portrait: SIGRUN, smug] He says you're light. Says "eat flatbread." Never said that before.
[portrait: SIGRUN, neutral] Neither have I. Eat something. Sleep — the Rift doesn't care.
[name: Sigrun] I do, a little. Don't tell anyone.
V140 = 2.
```

---

## Maps 864/865 — Wyrmscar Rift: **Sigrun's Confession & The Oath** (`V140 == 2 → 3`, `S153` — Key Event 1)
A canyon of red glass and ancient dragon-ribs (`864 :CAVE → 865 :DRAGONS_DEN`). 2 Dragon Tamers (`Lv 88`: Riders Hjal & Ama). **Glassfall Sliver #4** glints inside an old dragon hoard.
```
(Halfway down beside a cold roost, Sigrun slows her stride without looking back.)
[portrait: SIGRUN, neutral] Sovereign Valen trained me to be his heir. Did you know?
[name: Sigrun] I was going to wear that Crown.
[portrait: SIGRUN, sad] Then he told me I'd never survive the Tuning.
[name: Sigrun] And I was relieved. Do you understand? Relieved.
[name: Sigrun] For two years I watched him search for you, because it meant not me.
[portrait: SIGRUN, neutral] I wanted you to hear that before you swear over my fire.
```

### **The Draco Brazier (`CHOICE :ch19_oath` & `GO_LIARS_PYRE`)**
```
(At the Rift's heart burns a brazier of blinding white flame above the Draco Plate niche.)
[portrait: SIGRUN, neutral] Say aloud what you mean to do at Crownhaven.
[name: Sigrun] In Ashkaar, the white fire is the court. It knows a lie.
> "I'm going to give them back." (return)
  Script: pf_choose(:ch19_oath, :return)   # SIGRUN +3, RES +2
  \pf[PLAYER,neutral] I'm going to give them back.
> "I'm going to keep them safe, whatever it costs." (keep)
  Script: pf_choose(:ch19_oath, :keep)     # SIGRUN -1 (costs Sigrun's Ch21 Consent!), VALEN +3
  \pf[PLAYER,neutral] I'm going to keep them safe, whatever it costs.
> "I'm going to find out with my eyes open." (open)
  Script: pf_choose(:ch19_oath, :open)     # SIGRUN +2, RES +1
  \pf[PLAYER,neutral] I'm going to find out with my eyes open.
> [if resonance <= -2] "I'm going to end it. All of it." (ruin)
  Script: pf_choose(:ch19_oath, :ruin)     # SIGRUN -3, RES -3
  \pf[PLAYER,angry] I'm going to end it. All of it.
  (Sigrun's hand snaps to Salamence's Poké Ball — then slowly lowers.)
  [portrait: SIGRUN, shocked] ...The fire didn't burn you. You meant every word.
  [name: Sigrun] Come to my hall. Let's weigh that answer.
> "Whatever you want to hear."   ☠ GO_LIARS_PYRE (2-step warning!)
  \pf[PLAYER,neutral] Whatever you want to hear.
  (The white fire snaps crimson; the Rift walls shudder!)
  [portrait: SIGRUN, shocked] Take that back! Right now — the fire heard you!
  WARNING: The white flame has turned crimson. Ashkaar burns liars.
  [portrait: SIGRUN, angry] Say true, or say nothing!
  > Take it back.
    (The flame cools back to white.)
    [portrait: SIGRUN, neutral] ...Good. Try again. Speak as if it listens.
    (Returns to oath choices.)
  > I said what I said.
    \pf[PLAYER,neutral] I said what I said.
    (A pillar of blazing white-red fire leaps straight out of the brazier to Reshiram's cry!)
    Script: Prismfall.game_over(:GO_LIARS_PYRE)
    # Epitaph: "Ashkaar burns liars. The dragons remember it even when men forget."
[on :return / :keep / :open]
  (The white fire leans gently toward you, then flares skyward. Miles away, the Light Stone hums!)
  [portrait: SIGRUN, neutral] ...It heard you. Come to the Weighing Hall.
  [name: Sigrun] Earn the last seal before the sky catches fire.
Switch S153 CH19_OATH_SPOKEN = ON. V140 = 3.
```

---

## Maps 470–475 — **GYM 18: Sigrun Ashfall** (`Dragon`, `:DRAGONS_DEN` · Fought AT Cap `90` → UNLOCKS `95`!)
The Weighing Hall (`470` Gate → `471` Wyrm's Spine → `472` Statue Court → `473` Hoard Scales → `474` Warden Arena → `475` optional Weighing of the Heir Mastery). Gym trainers (6): Cool Trainers ×4, Ace Trainers ×2 (`Lv 87–89`).

### Map 474 — **Warden Arena (`V140 == 3 → 4`)**
```
[portrait: SIGRUN, neutral] Walk into Crownhaven with eighteen seals and open eyes.
[name: Sigrun] Show me you can stand when the whole sky burns!
[name: Sigrun] I've held back for two years. Not today!
BATTLE: Prismfall.gym_battle(18)
# Full 6-Mon Dragon-Lord Team on :DRAGONS_DEN (Fought AT Cap 90 — LOCKED):
#   Flygon (87) · Dragapult (88) · Haxorus (88) · Kommo-o (89) · Baxcalibur (89)
#   Ace: Mega Salamence (90)
```
- **Mega Evolution Bark (`Mega Salamence`):** `[bubble: SIGRUN, smug, sparkle] "Weighed and found wanting! Let's see if you break!"`
- **Win:**
```
[portrait: SIGRUN, happy] (breathing hard, laughing aloud for the very first time) There!
[name: Sigrun] Eighteen seals! All eighteen!
RECEIVE: DRAKE SEAL (Badge 18 — ALL 18 BADGES EARNED!).
SYSTEM: FESTIVAL OF CHAMPIONS LEVEL CAP UNLOCKED — PLAYER CAP RAISED TO 95!
RECEIVE: TM DRACO METEOR.
V140 = 4.
```

---

## Wyrmrest Gate: **Word from the Front & Night Flight** (`V140 == 4 → 6`)
*(STRICT NO-JOKES ZONE begins here through the entire Glass Dunes War & Truce!)*
```
(Outside the Weighing Hall at dusk, a sweat-drenched dragon-rider skids off an exhausted Flygon.)
[name: Ashkaar Rider] Lady Sigrun! The western dunes!
[if :war_legend != :neither]
  [name: Ashkaar Rider] Kyogre rose out of Lake Rime's Ice Vault!
  [name: Ashkaar Rider] It's dragging the Northern Sea across the Rimed Sands!
  [name: Ashkaar Rider] And your father took Brann's Light Stone straight to the front!
  [name: Ashkaar Rider] He swore: "If truth's fire won't ride to me, I'll carry it!"
[else]
  [name: Ashkaar Rider] Both hosts have broken camp onto the open dunes!
  [name: Ashkaar Rider] Isenmar's glacier-sledges and Ashkaar's dragon-wings clash at dawn!
[portrait: SIGRUN, angry] (vaulting straight onto Salamence) Climb on!
[portrait: SIGRUN, neutral] You swore your truth by our fire. Now prove it in the open!
V140 = 5.
```

### Map 930 — Bone-Carters' Camp on the Dry Tide at Dawn (`V140 == 5 → 6`)
```
[anim: night stars rushing past Salamence's wings; dawn breaking crimson over Ossaria's dunes]
(The bone-carters' white banner snaps over the Dry Tide. To the west, Isenmar's Mamoswine glacier-sledges and Cryogonal storm-weavers glow with Frost-Plate shards beneath a wall of storm-rain; to the east, Ashkaar's Salamence and Hydreigon wings bank above ember-crystals.)
[if :war_legend != :neither]
  (Westward across the Rimed Sands, grey seawater rolls straight across the desert — carrying Primal Kyogre's looming blue silhouette!)
[name: Elder Ossa] We bury whoever falls on Ossarian sand, either banner.
[name: Elder Ossa] I would greatly prefer fewer names today.
[portrait: SIGRUN, neutral] I am Ashkaar. I fly with my father unless you give me reason.
[name: Sigrun] Give me a reason, Champion of Eighteen.
```
- **Sidequest Hook — `SQ_WAR_MEDIC_EVAC` (`930` before advancing!):** Help a trapped caravan-medic and their bruised Audino clear a safe ridge path for wounded partner Pokémon from both sides before the vanguard charges (`HYPERPOTION x5`, `+1 War Trust`)!

### **MAJOR CHOICE `:war_climax`**
```
> Stand between both hosts. (stand_between)
  Script: pf_choose(:war_climax, :stand_between)   # RES +2, ACCORD +1; WAR_STOPPED if WAR_TRUST >= 4!
  [portrait: SIGRUN, shocked] ...Between both armies?
  [portrait: SIGRUN, neutral] Fine. Then I stand between with you. Let Father disown me.
> Back Ashkaar's Dragon-Wings. (back_ashkaar)
  Script: pf_choose(:war_climax, :back_ashkaar)    # SIGRUN +2, MARISOL -4, RES -1
  [portrait: SIGRUN, neutral] Then fly on my wing. Stay close.
> Back Isenmar's Glacier-Hosts. (back_isenmar)
  Script: pf_choose(:war_climax, :back_isenmar)    # MARISOL +3, SIGRUN -4, RES -1
  [portrait: SIGRUN, sad] Then go to Marisol's lines. If we meet on the glass — we meet.
V140 = 6.
```

---

## Maps 920, 924 & 925 — **The Vanguard Lines & Partner Tag Battle** (`V140 == 6 → 7`)
*(100% Pokémon-native vanguard clashes — `Lv 90–92`, Player Cap `95`!)*
- **`:stand_between` (`925` The Steamline, `:BLEED`):** Two single vanguard clashes (`Isenmar Trench-Scout Ulfa` & `Ashkaar Soldier Garrok`, `Lv 90`), then Tag Battle **PC + Sigrun** (`pbRegisterPartner(:LEADER_SIGRUN, "Sigrun", 19)`) vs. **Thane's Hirdman Styr + Ember-Rider Kessa** (`Lv 91–92`) on `:BLEED`! Sigrun: *"They finally agreed on something. It's us."*
- **`:back_ashkaar` (`920` Rimed Sands, `:FROZEN_LAKE`):** Two trench fights (`Ulfa` & `Bersi`, `Lv 90`), then Tag Battle **PC + Sigrun** vs. **Hirdmen Hjalmar + Torunn** (`Lv 91–92`).
- **`:back_isenmar` (`924` Siege Camp, `:DESERT`):** Two earthwork fights (`Garrok` & `Senna`, `Lv 90`), then Tag Battle **PC + Marisol** (`pbRegisterPartner(:LEADER_MARISOL, "Marisol", 19)`) vs. **Ember-Riders Vharn + Ashild** (`Lv 91–92`).
- *(WIN: sets `pfm(:war_partner_done)` and `V140 = 7`.)*

---

## Map 926 — **THE BATTLE OF THE GLASS DUNES (`WAR-1`, `V140 == 7 → 9`, `S154` — Key Event 2)**
*(Cutscene **`WAR-1`** from `story/13_CUTSCENES.md` §11!)*
- **If `:war_legend != :neither`:** `WAR-1` Shots 1–5 play as **Primal Kyogre's `Origin Pulse`** and **Reshiram's `Blue Flare`** (woken from Hrothgar's Light Stone answering your spoken oath!) slam together above the flooded dunes, fusing miles of wet sand into shimmering rainbow glass (`:DESERT → :WATER_SURFACE → :GLASS_DUNES`)!
  ```
  [if :back_ashkaar]
    (Kyogre surges out of its flood-sea, Origin Pulse roaring toward Ashkaar's riders!)
    BATTLE: Prismfall::Bosses.wild_battle(:KYOGRE_GLASS_DUNES)
    # Lv 92–93, 3 Bars; :DESERT → :WATER_SURFACE → :GLASS_DUNES; :catch => false!
  [else]
    (Reshiram unfolds blazing white wings overhead, Blue Flare aimed at Isenmar's sledges!)
    BATTLE: Prismfall::Bosses.wild_battle(:RESHIRAM_GLASS_DUNES)
    # Lv 92–93, 3 Bars; :DESERT → :WATER_SURFACE → :GLASS_DUNES; :catch => false!
  Switch S154 CH19_RESHIRAM_DONE = ON.
  ```
- **If `:war_legend == :neither`:** `WAR-1` (`legends: false` variant!) stages a fierce Warden-Ace showdown between **Sigrun's Mega Salamence** and **Anja's Mamoswine / Marisol's Gyarados** across the dry dunes while both hosts watch (`Reshiram` wakes at Wyrmscar Rift in `V140 = 11` below!).
- **`WAR-1` Climax & Outcome Resolution (`Shots 9–15`):**
  - **`WAR_STOPPED` (`stand_between` + `WAR_TRUST >= 4`):** You walk alone into the blinding beam clash as your colorless Legend shard flares white! Both beams desaturate and dissolve into falling snow; Kyogre pulls its flood-sea back to the ocean; Reshiram dips its white head once toward you and Sigrun before banking north toward Crownhaven!
  - **`WAR_BOTH_BROKEN` (`stand_between` without earned Trust):** Neither army halts; the clash detonates across both front lines, glassing both vanguards upright; both kingdoms forfeit their second Festival seat.
  - **`WAR_ASHKAAR_WON` / `WAR_ISENMAR_WON`:** The defeated host pulls back behind Skaldfast or Siege Camp earthworks and forfeits a Festival seat; the opposing Warden remembers which side you took in Ch21!

### **The Truce, Meridian's Calibration & The 18-Badge Chord (`V140 == 8 → 9`)**
```
(Steam curls off miles of rainbow glass. In the silent center stand you, Sigrun, and [if :war_prisoner != :leave] Anja [else] Marisol.)
[portrait: SIGRUN, neutral] (carrying across both hosts) Enough! Reshiram has flown north!
[name: Sigrun] Nobody won this morning that the dead would agree with!
[if :war_prisoner != :leave]
  [portrait: ANJA, neutral] Settle it at Crownhaven. By the Boon. Both crowns, one table.
  [name: Anja] I'll count the votes myself. I'm good at counting.
[else]
  [portrait: MARISOL, neutral] Settle it at Crownhaven. By the Boon.
  [name: Marisol] I'm sick of burying sailors in Ossarian sand.
(Across the glass plain, Isenmar's glacier-hosts and Ashkaar's dragon-wings recall their battle formations.)
[name: Larch (radio)] Child! Look up at the sandstone mesa behind Ashkaar's camp!
(On Map 929 Observers' Mesa, Dr. Quent beams happily as Meridian techs fold brass telemetry tripods fast!)
[name: Quent (distant)] Lovely reading. Simply lovely!
[name: Larch (radio)] That wasn't a battle to Voss. That was a calibration!

(THE 18-BADGE CHORD — PLAY SE: PF_Badge_Chord_18.ogg!)
(Standing on the cooling rainbow glass, your badge case vibrates. All eighteen seals chime together in one pure ascending crystalline chord — echoing across the whole plain toward Crownhaven!)
[if :ch14_telemetry == :leave]
  (High on the northern horizon, a Meridian airship banking above the mesa turns immediately toward Crownhaven.)
[if :ch14_telemetry == :sabotage]
  [name: Larch (radio)] ...He bought it! A quarter-tone flat on all eighteen tones!
  [name: Larch (radio)] Every lock in that arena is tuned to a wrong note!
[if :ch14_telemetry == :destroy]
  (The eighteen tones ring out clear and unmonitored — belonging to nobody but you.)
V140 = 9.
```
- **Post-Truce Quests & Hangouts:**
  - **`OS_GLASS_NECROPOLIS` (Zainab, `926`):** Record ten fallen names on the new glass plain for Ossaria's tomb-law registry; reward **Cufant "Patience"** (`Lv 58`, Sheer Force).
  - **Hangouts:** Marisol at Rimed Sands (`920`) and Anja at Siege Camp's well (`924`, if freed).

---

## Map 928 — Command Pavilion: **Dominar Hrothgar (`:ch19_dominar`) & Armistice (`:war_terms`)** (`V140 == 9 → 11`)
```
(The Command Pavilion. White oath-brazier burning beside the empty cradle-cloth on Hrothgar's map table. Dominar Hrothgar stands in a scorched red coat, one burnt palm bandaged.)
[portrait: HROTHGAR, neutral] My daughter flew you straight into my war.
[name: Dominar Hrothgar] Speak plainly. The white fire is lit.
[name: Dominar Hrothgar] Meridian leased my sand, sold Synchro-Collars to both camps, and watched from a hill.
[name: Dominar Hrothgar] Give me one reason to fly FOR Crownhaven instead of burning Zenith!
```
- **`:ch19_dominar` Resolution:** Succeeds if (`:ch9_lightstone == :wyrmrest` AND carrying `ARBITER BLUEPRINTS` or `LARCH PAPERS`) OR `bond(:SIGRUN) >= 4` *(and Isenmar didn't win without mercy)*:
  ```
  [if swayed]
    [portrait: SIGRUN, neutral] (from the tent flap) Father. I weighed them. They are true. Fly.
    [portrait: HROTHGAR, neutral] If a god stands in Meridian chains, dragons break them.
    [name: Dominar Hrothgar] Not for the Accord. For the god. My wings fly north.
    Script: pf_choose(:ch19_dominar, :swayed)   # DOMINAR_SWAYED = true!
  [else]
    [portrait: HROTHGAR, neutral] Good words. Still, my riders go home after the truce.
    Script: pf_choose(:ch19_dominar, :failed)
  ```
- **Armistice (`:war_terms`, ONLY if one side won — Skaldfast Great Hall):** Thane Eirik and Dominar Hrothgar glare across a long oak table while **Prince-Elector Kassan** sits uninvited at the foot eating dates (*"Nobody signs anything about my sand without me."*). Choose **Mercy** (both armies vacate Ossaria; `RES +2`), **Reparations** (Kassan bills both; `ACCORD +1`), or **Occupation** (poisons *Homecoming* Good Ending; `RES -2`).
- **If `:war_legend == :neither` (`V140 == 10 → 11`):** Back at Wyrmscar Rift-shrine, Brann's Light Stone cracks open in blinding white flame! Battle **`:RESHIRAM_WYRMREST`** (`Lv 92–93`, 3 Bars, `:DRAGONS_DEN`, `:catch => false`, sets `S154 = ON`).
- **Reshiram's Bow (Every Path):** Reshiram lands calmly before Sigrun, lowers its massive white brow to touch her dragonhide shoulder once, and launches north toward Crownhaven. Sigrun stares at her raised hand: *"...It answered the truth you spoke."*
- **Optional Sidequest `AS_LIGHT_STONE_HOME`:** Walk the empty cradle-cloth back down Wyrmscar Rift truthfully for the **Dragon Scale**.

---

## Maps 868, 892, 880–893 & 884–888 — **The Road to Crownhaven** (`V140 == 11 → 13`)
- **Rainbow Scar (`868`, `:RAINBOW`):** All eighteen Imprints bleed together into luminous light, tinting your sprite sequentially through all 18 colors! **Glassfall Sliver #5** gleams at center.
- **Dominar's Toll (`892`):** Pass-Guard **Orrin** (`Lv 92`: Pyroar, Tyrantrum, Archaludon, Charizard — *"An old toll. Always a battle."*). Salutes afterward if `DOMINAR_SWAYED`.
- **Pilgrim Pass (`880`), Pilgrim's Rest (`890`) & Coronation Road (`893`):** Festival crowds and 18-color ribbons! **Hangout: Edda at Pilgrim's Rest** (*Last Port*: *"Wouldn't miss it. Got a long-odds bet on."*). 3 trainers (`Lv 91–92`: Pilgrim Ennis, Ace Trainer Corinne, Festival Hopeful Dane).
- **Final Approach (`V140 == 12 → 13`):**
  - **Sovereign's Ascent (`884–886`, if `standing(:ACCORD) >= 4` or `ROYAL WRIT`):** Processional stair with Wardguard banners (*"Mind the forty-third step, it's been loose three hundred years."*).
  - **Glassfall Scar (`888`, otherwise):** Edda's smugglers guide you through roped-off Lower Crownhaven past the forty AF 290 Fixed statues — ending at a clean, empty **child-sized space** on the flagstones where five-year-old you once stood and didn't fall. *(You don't fit anymore. You stand in it anyway.)*

### Chapter Close — **Crownhaven's Gate (`V140 == 12 → 13`)**
```
(High above the clouds shines Crownhaven — and at its heart rises the eighteen-sided Meridian Prism Arena, blazing gold and glass. Beneath its flagstones wait eighteen locks.)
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
- **Trainers (20, Lv 85–92, Standard Mode):** `860` (2), `861` (3), `870` (1 + opt. Brome), `872` (3), `864` (2), `880/893` (3), Gym 18 (6).
- **Major / Boss Fights (Cap `90 → Festival Cap 95`!):** **Gym 18 Sigrun Ashfall** (`Lv 87–90`, Full 6-Mon, Mega Salamence 90 → **Drake Seal unlocks Cap `95`!**), War Lines Gauntlet & Partner Tag Battle (`Lv 90–92`), Multi-Bar **Reshiram / Kyogre** (`Lv 92–93`, 3 Bars), Dominar's Toll Orrin (`Lv 92`).
