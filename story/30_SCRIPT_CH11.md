# Script: Chapter 11 — "The Sleeping Whale" (Hart Road, Frostfang Pass, Rimeholt, The Thaw & Kyogre, Gym 10 Anja Sorrel, Ebbmouth Strike & Mast Road)

> **SUPERSEDED (2026-12-26).** This is the story before the December reboot: do not build, cite or review from it. The built story is `story/50` to `70_REBOOT_SCRIPT_*.md`; the story that ships is v8 (`CANON.md` section 3). See `CANON.md` at the repository root.

> **Levels and caps** in this script are from when it was written (the 12-07 reboot); the game's are in `design/LEVEL_CURVE.md` and `pbs/trainers.txt`.

> **Final playable script** for Chapter 11 (**Act III — Fault Lines**, 2026-12-07 Story Reboot).
> **Scope:** **The Hart Road** (`700` Hart's Run, `701` Hoarwood, `710/711` Snowbriar, optional `703` Gossamer Heartwood, `704/705` Frostfang Pass, `712` Whalebone Road), **Rimeholt & Lake Rime** (`300–314`, `:FROZEN_LAKE → :WATER_SURFACE`), **The Thaw & Kyogre Awakening** (`THAW-1`), **Lake Hall Surviving Glacier Shelf** (`310–313, 315–316` — **Gym 10 Anja Sorrel**, `:FROZEN_LAKE`), **Thane's Seat Court** (`307`), **Ebbmouth Strike Detour** (`160, 167`, optional `723`), and **The Mast Road** (`720` Thane's Sled-Road, `721` Mast Glacier, `730/731` Anchorhold, optional `728` Stillwater).
> **Player Level Cap:** **`64`** (unlocks **`68`** upon earning **Badge 10 — Rime Seal**). **Standard Story Mode ONLY.** Every major trainer fields **6 Pokémon**.
> **Past-Cap Law (Act III):** Directorate Officers Ostrander & Vell (`Lv 65–66` tag), **Primordial Awakening `Kyogre` (`Lv 67–68` multi-bar boss vs. Cap `64`!)**, and Ebbmouth Directorate Strikebreakers (`Lv 65–66` tag).
> **100% Pokémon-World Soul:** Pure Pokémon-native conflict — Isenmar's Ice/Sea Leviathan hosts ride **Mamoswine & Avalugg glacier-sledges** flanked by **Lapras, Walrein, Gyarados, Cetitan, & Cryogonal** storm-weavers carrying resonant **Never-Melt Ice / Frost-Plate Shards**; Directorate strike squads field **Synchro-Collared** Pokémon!
> **Traveling Crew:** **PC + Juno + Rook** (Juno practicing Greenward speeches while Rook records zero footage and cheers her on; after War erupts, Juno escorts Rimeholt refugees to Elowen while Rook slips incognito into Zenith to pull Spire logs via Calla Wren!).
> **Sources:** `03_ACT_III_FAULT_LINES.md`, `06_ACT_III.md`, `09_MYSTERIES_FORESHADOWING.md`, `10_CHOICES_ENDINGS.md` (`:war_warning`, `:anja_exposed` / `:ch11_anja`, `:ch11_strike`, `GO_THIN_ICE`, `GO_WEATHER`, silent `:ruin_seed_thaw`), `13_CUTSCENES.md` (`THAW-1`), `14_WAR_AND_BLESSING.md`, `15_COMEDY.md` (Ch11 `"Toes"` & Strict No-Jokes Zone during Thaw), `16_SIDEQUESTS_AND_BONDS.md` (`EL_BRIDE_TREE_HEART`, `IS_WHITE_STAG`, Old Halla's Cetitan Bull Rite, `IS_ELEVEN_YEARS`, `IS_SINKING_QUARTER`, **`IS_YUKI_HEARTH`** Froslass Yuki-onna, **`CB_ANJA_HERD`**, `:sq_doctors_cell` hook).

## Conventions
- **Portrait Cast:** Juno, Rook, Anja, Marisol, Teo, Voss (screens), Valen (Circular), Eirik (`EIRIK`, 1-portrait), Dominar Hrothgar (`HROTHGAR`, screen).
- **Plain `[name: X]`:** Tage (tower technician), Bryn (pass-warden), Ashkaar Flygon Rider, Kari (Snowbriar trapper), Liv (Anja's granddaughter), Old Torstein, Old Halla Brinesdottir, Directorate Officers & Foreman, Gate Skald, Ice-Climbers, Gale Post Loader, route/town NPCs. Kyogre is a Pokémon (staging only).
- **Gym Call:** `Prismfall.gym_battle(pfm_gym(:LEADER_ANJA), double: false)` (Single Battle, `:FROZEN_LAKE`, Cap `64`).
- **Counter:** `V132` (`CH11_STEP`): `0` leaving Verdance · `1` `:war_warning` on Frostfang Pass · `2` Rimeholt arrival · `3` "Toes" & harbour drill · `4` The Thaw (`S128`, `V107 = 1`, tag battle, `GO_THIN_ICE`) · `5` Kyogre Awakening (`S129`, `GO_WEATHER`) · `6` Gym 10 Anja Sorrel won (`Rime Seal`, Cap `68`) · `7` Thane's Seat Court (`:anja_exposed` / `:ch11_anja`) · `8` Day Three War Declared (`V122 = 2`, Rook slips to Zenith) · `9` Ebbmouth Strike (`S130`, `V108 = 3`, `:ch11_strike`) · `10` Anchorhold `"LARCH SPEAKS TONIGHT"` (`V102 = 12`).

---

# CHAPTER 11 — "The Sleeping Whale"

**Chapter start:** `V101 = 3`, `V102 = 11`, `V132 = 0`.
`CHAPTER CARD: Chapter 11, "The Sleeping Whale".`
*(Juno travels as follower unless `JUNO_ESTRANGED` [`bond(:JUNO) <= -5`], in which case she rides ahead alone and `[estranged]` branches replace road lines, with Anja partnering during the Thaw.)*

## Map 281 — Verdance PC: **"Walking Papers"** (`V132 == 0`)
```
(Morning. The trail of white ink-flowers reaches across the Heartgarden outside. Juno stands by the door in a travel coat over her Warden's sash beside Rook, who wears a neat moth-silk scarf.)
[portrait: JUNO, panic] "—and the Greenward bloc proposes sustainable Imprint—" Ugh, too stiff!
[portrait: ROOK, happy] Relax, Warden! You already threw the Queen's knights off your tulips!
[portrait: JUNO, neutral] Nice scarf, by the way. Tamsin's weave?
[portrait: ROOK, blush] ...She said northern passes get drafty. Don't make it weird.
[portrait: JUNO, happy] I'm heading north to Rimeholt! Anja Sorrel signed Meridian's heat deal.
[name: Juno] If the Greenward can't talk to her, we can't talk to anybody. Plus, your tenth gym!
[estranged] (A short green note sits on the counter: "Took the mail-sled to Rimeholt. — J.")
```
*(Map `284` north gate: Thornguard Sergeant mentions Thane Eirik asking about southern grazing rights `"in case he needs to move people"` — early evacuation seed! If `OGERPON_TRUSTED`, Ogerpon waves Juno off at the arch and returns to guard Elin's Bride Tree.)*

## Maps 700 Hart's Run · 701 Hoarwood · 710/711 Snowbriar · 703 Heartwood
```
(Map 700 — Hart's Run. Frost creeps across rolling downs. Juno rehearses her speech on your lead Pokémon while Rook gives quiet thumbs-ups with zero cameras out.)
[portrait: JUNO, neutral] "Your Majesty, no Plate should be drained past what its land bears—"
[name: Juno] Wait — is "drained" rude? *(Your Pokémon sits down politely.)*
[portrait: JUNO, sad] Yeah. The Thane's going to sit down too.

(Map 701 — Hoarwood. First snow drifts through birch crowns; Juno's wreath petals curl shut.)
[portrait: JUNO, happy] It's SNOW! Verdance never— oh, stars, it's FREEZING!
[portrait: ROOK, smug] Told you. Tamsin's scarf is winning right now.
```
*(Map `710/711` Snowbriar hooks **`IS_WHITE_STAG`** [Lodge-Keeper] AND our signature Pokédex-lore sidequest **`IS_YUKI_HEARTH` — *The Hearth in the Whiteout*** from old trapper **Kari** by the lodge hearth: a grieving snow-woman **Froslass** freezing travelers' bootprints on Frostfang Pass to stop them stepping into Lake Rime's hidden crevasses — subverting the Yuki-onna legend with Prismfall's Fixing empathy!)*
```
(Wardens' Circular at 711 PC:)
ODESSA: SKYREACH WEATHER: wind. FORECAST: wind. Mail delayed by wind.
DORIAN: *(Enter WIND, stage left.)*
```

## Map 704/705 — Frostfang Pass: **"Those Aren't Caravans"** → **War Choice 1 `:war_warning`** (`V132 == 0 → 1`)
```
(Bitter-clear morning atop the pass. North-east past the Mast Glacier's white tongue stretch Ossaria's bone sands — dotted with fifty rising columns of grey cookfire smoke beneath a slow wheeling ring of Salamence and Dragapult wings!)
[portrait: JUNO, shocked] [emote: dots] Larch's map shows zero towns out there.
[portrait: ROOK, neutral] Those aren't caravans. Look at the wings circling above the smoke.
(Pass-warden Bryn steps from her stone watch-hut carrying a brass spyglass.)
[name: Bryn] Cookfires. Four days running. Counted a hundred and sixty dragon-wings at dusk.
[name: Bryn] That's Prince-Elector Kassan's leased Ossarian sand. Ashkaar shouldn't be there.
[name: Bryn] Rimeholt brushed off my signal. Said the Thane "knows all movements." He doesn't.
(Behind the cairn shelters a young Ashkaar rider beside a shivering Flygon with a torn wing-strap.)
[name: Ashkaar Rider] Don't call the watch! My Flygon threw a pinion in the glacier gale!
[name: Ashkaar Rider] *(glancing at the smoke)* You saw them. Dominar Hrothgar ordered silence.
[portrait: JUNO, neutral] *(quietly)* I have a Warden's Circular relay. Who do we warn, \PN?
```
**CHOICE `:war_warning`** *(War Choice 1 — `14_WAR_AND_BLESSING.md`)*
```
> Tell Bryn to dispatch straight to Thane Eirik's hand under Juno's seal. (warn_isenmar)
  Script: pf_choose(:war_warning, :warn_isenmar)
  [name: Bryn] With a Warden's seal they can't bin it! Corvisquire — straight to Rimeholt!
> Tell the rider to carry word east: Isenmar's watch saw them. (warn_ashkaar)
  Script: pf_choose(:war_warning, :warn_ashkaar)
  [name: Ashkaar Rider] Hrothgar hates losing surprise. Might pause him — or hurry him.
> Broadcast openly on the Wardens' Circular to every Warden and Sovereign Valen! (warn_both)
  Script: pf_choose(:war_warning, :warn_both)
  [portrait: JUNO, neutral] Every crown sees it at once. Nobody starts a war in the dark!
  (Later on Rimeholt's Circular — Valen's reply: "Received, Warden Hale. Both crowns notified.")
> Say nothing. (silent)
  Script: pf_choose(:war_warning, :silent)
  [portrait: JUNO, sad] It isn't our war yet... right?
  (Behind you, the Flygon lifts limping into the eastern wind.)
V132 = 1.
```

## Map 712 Whalebone Road → Rimeholt (`300–314`, `:FROZEN_LAKE`) (`V132 == 1 → 3`)
```
(Map 712 — Whalebone Road descends onto frozen Lake Rime: a timber-and-whalebone city standing directly atop the sea-ice around four tall steel Meridian geothermal heat-towers breathing hot steam.)
OLD MAN (singing): "Sleep, old whale, under the white / Wake when the ice remembers your name."
[name: Old Man] Used to sing that once a winter. Now folks sing it every night.

(Map 303 — Icewall Gate. Brass Mandate arch gleams against whale ribs.)
SCREEN: ◆ PRIORITY GUEST ◆ Welcome to Rimeholt, \PN. Warmth is a right. — Meridian Heat.
[name: Gate Skald] Ice past the towers is grey and wet. Machine swears it's "within tolerance."
(Along the harbour edge, Anja's Mamoswine and Lapras herds stamp and howl desperately toward the black water — Pokédex: Lapras and Walrein sense deep-ocean tremors miles away!)
V132 = 2.
```
### Map 300 — Harbour Drill & Comedy Scene Ch11 **"Toes"** (`V132 == 2 → 3`)
```
(Tall, scarred Warden Anja Sorrel drills a row of fur-hooded children on the harbour ice.)
[portrait: ANJA, neutral] What do you do when the ice sings?
CHILDREN: Lie down flat!
[name: Anja] And when the lake breathes?!
CHILDREN: RUN TO THE TOWERS!
[portrait: ANJA, smug] Good. Off to school. *(She turns, eyeing Juno's sheaf of papers.)*
[portrait: JUNO, happy] Warden Sorrel! The Greenward bloc believes sustainable Imprint—
[portrait: ANJA, deadpan] How many toes have you got, girl?
[portrait: JUNO, shocked] [emote: question] ...Ten?
[portrait: ANJA, deadpan] Come back in February and tell me your policy.
[name: Anja] You want me choosing between your principles and my grandkids' toes?
[name: Anja] Easy choice. Toes. Every time. The heaters stay on.
(She strides toward her restless Lapras herd. Juno whispers furiously to you and Rook.)
[portrait: JUNO, sad] She's terrifying. I want her to like me so much.
[portrait: ROOK, deadpan] Honestly? Same.
V132 = 3.
```
*(Optional pre-Thaw harbour beats on `300/304/306/314`: meet gentle technician **Tage** beside Tower Two ["Tower Three hit 112%, still within tolerance — we raised the tolerance in spring!"]; Old Torstein fishing at his hole atop an evolved Avalugg; and **Thane Eirik** in Whalebone Keep `306`: "Ten years ago winter killed four hundred babies and elders. Since Ashkaar shut the passes and cut Cindervault's flame-pipe, our towers draw straight from the lake. My sister says the lake holds — so it holds." Note: if PC shut Cindervault's tap in Ch9A, Eirik adds darkly that someone down south left Rimeholt to drink its own lake!)*

---

## THE THAW & KYOGRE AWAKENING (`THAW-1`, `V132 == 3 → 5`) *(STRICT NO-JOKES ZONE!)*
*(Triggered on resting at `301` PC after talking to Anja — 100% Pokémon-Native Catastrophe! Zero jokes, zero emotes until dawn!)*
```
(Midnight. Windows rattle violently. Outside, Anja's Mamoswine and Lapras herds roar toward the dark ice while all four Meridian heat-towers flare blinding overload white!)
[portrait: JUNO, panic] \PN! Rook! The tower lamps turned white — the lake's roaring!
Script: Prismfall.checkpoint
(You sprint onto wet harbour ice. Inside Tower Two's hut, Tage stares frozen at crimson dials.)
SCREEN: DRAW 141% · 148% · 155% · ICE LOAD SENSOR: — · — · —
[name: Tage] Load sensor died an hour ago! I need Lumen authorization to cut—
[portrait: JUNO, angry] I'm a Warden! That's authorization! WAKE THE CITY!
(Tage smashes the alarm glass. Every horn in Rimeholt wails — drowned beneath a cathedral-loud thunderclap straight through the soles of your boots!)
```
### Map 309 — Sinking Quarter: **Lake Rime Splits (`:FROZEN_LAKE → :WATER_SURFACE`)**
```
(A jagged black chasm tears straight across the harbour! Half of Net Row tilts like a tipping table; glowing fishing piers slide slowly into churning glacial water! Families scramble onto Mamoswine sledges while Rook helps haul elders toward the upper ice!)
Switch S128 CH11_THAW = ON. Variable V107 RIMEHOLT_STATE = 1.
(On the bedrock tower stair, two Directorate Officers block fleeing locals to haul Lattice cores.)
[portrait: JUNO, angry] People are in freezing water! Drop the crates and HELP!
[name: Directorate Officer] Forty million crowns of Lattice cores! Orders are clear — back off!
[if !JUNO_ESTRANGED]
  Script: pbRegisterPartner(:RIVAL_JUNO, "Juno", Prismfall::Rival.version_for(5))
  [portrait: JUNO, angry] \PN — clear this stair!
[else]
  Script: pbRegisterPartner(:LEADER_ANJA, "Anja", 1)
  [portrait: ANJA, angry] My lake. My city. Clear my stair, southerner!
WARNING: PAST-CAP TAG BATTLE! Directorate Officers field Lv 65–66 Pokémon (Player Cap: 64)!
Script: setBattleRule("fieldChange", [2, :WATER_SURFACE, "The ice beneath the battlefield gives way!"])
BATTLE: MERIDIAN_DIRECTORATE "Ostrander" & "Vell" (Tag Battle, Past-Cap Lv 65–66):
  Ostrander: Magnezone (65), Kingambit (65), Bronzong (66)
  Vell: Pelipper (65), Toxapex (65), Dragalge (66)
Field: :FROZEN_LAKE → :WATER_SURFACE on Round 2!
(WIN: Their Lattice cart plunges into black water; one officer sinks onto the step pulling his helmet off: "Not even my machines...")
```
### **"It's Proof"** → **`GO_THIN_ICE`**
```
(Tage stumbles out of the tilting tower hut clutching a small cache cylinder, staring back at the main data rack glowing green two steps inside.)
[name: Tage] The full override log's still inside! Two steps — it proves Lumen raised the cap!
> Go back inside for the main data core.
  > The hut sits on grey cracking ice. Step inside anyway?
    > Go in.
      (Two steps. Your hand closes on the rack. The ice remembers every weight — and vanishes cleanly beneath you into black glacial silence.)
      Script: Prismfall.game_over(:GO_THIN_ICE)
      # Epitaph: "You went back for the proof. The lake kept it, and you."
    > No.
> Haul Tage clear off the tilting platform!
  (You and Juno drag him back just as the hut hisses down into black water.)
  [portrait: JUNO, neutral] You saw the numbers. Remember them. You're the proof.
  (Tage presses the cylinder into your palm: "Keep it — they won't search a guest.")
  (Received: TOWER CACHE — carries into Ch12's Larch Papers!)
V132 = 4.
```
### **"The Lake Breathes"** → **`GO_WEATHER`** & **Primordial Awakening: `Kyogre` (`Lv 67–68`)**
```
(Total silence drops across the harbour. The whole sea lifts slowly — like vast lungs filling — and sighs out. Beneath the black trench ignite two colossal cyan-gold markings!)
(Your chest scar burns white-hot! Primal rain explodes out of a midnight sky!)
[portrait: ANJA, panic] THAT'S NOT A POKÉMON — THAT'S WEATHER! EVERYBODY TO TOWER FOUR!
> Charge straight onto the broken ice to fight it now!
  > Anja warned you to run! Face the sea on collapsing floes?
    > Fight it.
      Script: Prismfall::Bosses.wild_battle(:KYOGRE_WEATHER)  # Lv 80 unwinnable wave
      (Kyogre rolls once like a sleeper turning in bed; the ice slab flips vertically into darkness.)
      Script: Prismfall.game_over(:GO_WEATHER)
      # Epitaph: "You tried to fight the sea. The sea didn't notice."
    > No.
> Sprint across the cracking harbour ice to Tower Four's bedrock platform!
```
*(Short 1-screen crack-sprint using Gym 10 ice-slide rules: optionally rescue a net-mender's child, an elder's sled, and a trapped Lapras calf along the way!)*
```
(Atop Tower Four's bedrock platform, Anja hauls survivors up the ladder while torrential tropical rain hammers the frozen sea — sweeping east across the Mast Glacier straight toward Ossaria's dunes!)
(Primal Kyogre breaches beside the steel pilings with an earth-shaking oceanic roar!)
CUTSCENE: pfm_cutscene(:CH11_KYOGRE_HARBOR_SAKUGA)
  # Live-map Sakuga v4 on Rimeholt Harbor: Primal Kyogre unleashes Origin Pulse across the breaking pier;
  # Marisol's Milotic catches the surge in a prismatic Mirror Coat barrier while Lapras answers with Freeze-Dry
  # (Ice move that hits Water-type Kyogre for 2x Super-Effective damage!) to buy the harbor refugees time!
WARNING: PAST-CAP MULTI-BAR LEGENDARY BOSS! Primal Kyogre surges at Lv 67–68 (Player Cap: 64)!
BATTLE: Prismfall::Bosses.wild_battle(:KYOGRE_ISENMAR) — Multi-Bar Boss (Lv 67–68, No Catch!)
  Bar 1 (:FROZEN_LAKE → :WATER_SURFACE) · Bar 2 (Primal Surge — Legend Plate shard flares painfully!)
  Bar 3 (PC + Juno + Anja calm/repel it; Resonance >= +2 unlocks Harmony calming beat!)
(WIN:)
[if calmed]
  (White-gold light shines between your fingers over your sternum scar. Kyogre's vast eye stills — gazing at you as if you were very small and very familiar — before sinking gently into the deep trench.)
[else]
  (Exhausted, Kyogre sinks back beneath the churning trench — while its colossal rain-front marches east across the glacier toward Ossaria's desert camps!)
FIELD NOTES: "The Sleeping Whale has woken — and the sand to the east is drowning."
Switch S129 CH11_KYOGRE_DONE = ON. V132 = 5.
```

---

## Map 303 — Rimeholt Refugee Pens: **The Gate Kaito Won't Close** *(Voice-Polished — story weak-spot fix #5, design/STORY_WEAK_SPOTS.md)*
```
[Grey morning after the Thaw. Families from the drowned quarter crowd the Thane's timber pens around steaming cauldrons. In a salt-stained dojo jacket, KAITO REN ladles broth down the rail with his tall SAWK and sleepy young RIOLU at heel — a long road from Ferrow's Landing.]
[portrait: KAITO, happy] Heard Rimeholt was short on hands. Ferrow's Landing had two to spare.
[A Thane's guard swings the pen's iron gate shut with a harsh clang and reaches for the bolt. Riolu jolts flat against Kaito's boot. Kaito's ladle stops dead in mid-air, broth dripping onto the slush.]
[portrait: KAITO, angry] Leave that gate open.
[name: Guard] Thane's orders, Warden. Keeps folk from wandering back onto soft ice.
[Kaito lowers his voice until only the guard and you can hear it — quiet as stone before a slide.]
[portrait: KAITO, sad] Then stand in the doorway. Don't throw the latch. Nobody inside this fence committed a crime.
[The guard glances at Sawk — motionless, huge, black belt knotted tight — and steps back with the iron bar unlatched.]
[Kaito exhales once and sets the ladle cleanly on the kettle rim, not quite meeting your eyes.]
[portrait: KAITO, neutral] Sorry. Old habit. I'll tell you what it's from one day. Not today.
```

## Dawn Over Net Row → **Gym 10: Warden Anja Sorrel** (`Ice`, `:FROZEN_LAKE`, Cap `64`, `V132 == 5 → 6`)
```
[Map 314 — Net Row ends in open black water dotted with half-submerged roofs. Rain drips off Anja's Mamoswine-hide coat as she stands on a flooded pier beside Rook and a shivering Juno cradling a rescued infant.]
[portrait: ANJA, sad] I read every single page, southerners. Every month Meridian sent the draw and ice-load logs straight to my desk.
[name: Anja] Every month the ice read thinner, and Meridian stamped "within tolerance" in tidy gold ink—and I signed at the bottom.
[name: Anja] Ten winters back we buried four hundred and twelve elders and babies before March thaw. After those towers lit, we buried eleven.
[portrait: ROOK, sad] [quietly, glancing at you] ...Four hundred and twelve down to eleven. Voss showed us that exact ledger in Duneholt.
[portrait: ANJA, sad] I READ those load numbers. And I signed anyway, because my grandkids' toes were warm.
[portrait: JUNO, crying] Flowers, heaters—everything keeps blooming and staying warm, and nobody ever tells us what's cracking underneath until it breaks...
[portrait: ANJA, neutral] My brother holds court at noon. Before he strips my seal in front of the town, come to the Lake Hall.
[name: Anja] The north glacier shelf still holds weight. You earned a Warden's test—take it while my name is still on the ice.
```
### Maps 310–313, 315–316 — Lake Hall Surviving Glacier Shelf (**Gym 10 — Anja Sorrel**, Cap `64`)
*(Cracking-ice slide puzzle: "Ice remembers weight." Liv offers puzzle hints.)*
```
[Map 313 — Clear glacier floor over black water. Anja stands unbowed, pipe gone, eyes hard as winter flint.]
[portrait: ANJA, neutral] Ice remembers every bootstep, every hairline fracture, every cowardly signature.
[name: Anja] Southerners always think frost is the enemy. No—frost kept our roofs standing. Water's the enemy.
[portrait: ANJA, angry] My herd warned me weeks before I admitted it. Show me whether your footing holds weight!
```
```
BATTLE: LEADER_ANJA "Warden Anja" (Single Battle — Cap 64 — LOCKED 6-MON HERD TEAM)
  Walrein (61) · Froslass (62) · Weavile (62) · Avalugg (63) · Cetitan (63) · Ace: Mamoswine (64)
Field: :FROZEN_LAKE (cracks toward :WATER_SURFACE).
Froslass Line (Yuki-onna Pokédex lore!):
  [portrait: ANJA, neutral] Froslass freezes lost steps so travelers stop walking toward the drop!
Ace Line (sending out Mamoswine "Matriarch"):
  [portrait: ANJA, sad] Matriarch warned me for weeks... Forgive me, old girl. Show them our weight!
LoseText: "The ice held for you. Wish it had held for me."
```
```
[WIN:]
[portrait: ANJA, neutral] Clean footing. Better than mine. Take the Rime Seal.
[Received: RIME SEAL — Badge 10! Player Level Cap raised to 68!]
[Received: TM13 Ice Beam!]
[name: Anja] Tell the climbers at Icewall Gate I cleared you for HM Rock Climb — and grab a Super Rod.
[portrait: ANJA, sad] Now come up to Whalebone Keep. My brother's court starts at noon.
V132 = 6.
```

---

## Map 307 — Whalebone Keep: Thane's Court & **MAJOR CHOICE `:anja_exposed` / `:ch11_anja`** (`V132 == 6 → 7`)
```
[Whalebone rafters loom over wet fishers, skalds, Directorate officers, a dry Meridian Delegate, and sleepless Thane Eirik. Anja stands alone in the center of the hall.]
[portrait: EIRIK, angry] Two hundred and six people lost their homes — or worse — before dawn.
[name: Meridian Delegate] Majesty, our towers operated strictly within tolerances signed by Warden Sorrel.
[portrait: EIRIK, neutral] [turning to you] You stood on Tower Two beside the technician.
[name: Eirik] Tell this hall what his console read before my lake split open.
```
**MAJOR CHOICE `:anja_exposed`** *(compatibility alias `:ch11_anja`)*
```
> Expose Anja's suppressed fracture readings aloud — every number. (expose)
  Script: pf_choose(:anja_exposed, :expose); pf_choose(:ch11_anja, :expose)
  [if choice(:war_warning) == :silent]
    Script: pfm_set(:ruin_seed_thaw)   # Silent Act III Ruin-route seed (parked!)
  [You lay out the 155% draw, dead load sensor, and signed monthly logs. Tage rises trembling: "It's true. I'll swear it."]
  [portrait: EIRIK, angry] My sister is stripped of her seat in this hall — and Meridian is EXPELLED from Isenmar!
  [Anja pauses at the door, eyes winter-flint.]
  [portrait: ANJA, neutral] You did right. I'd have done the same. I'll never forgive you for it.
  [Shatters Meridian's northern backing early; hardens Eirik; costs Anja's Act V Consent!]
> Stay silent and let Anja face her people herself. (let_confess)
  Script: pf_choose(:anja_exposed, :let_confess); pf_choose(:ch11_anja, :let_confess)
  [You meet Anja's eyes quietly. She squares her shoulders and looks straight at her brother.]
  [portrait: ANJA, neutral] I knew, Eirik. Every month I read the ice load and signed anyway.
  [name: Anja] Four hundred coffins ten winters ago, Eirik—I signed because our babies were warm! I'd sign again for last winter, just not for this!
  [portrait: ANJA, angry] [to the Delegate] Meridian stamped "within tolerance" over my lake and lied while my herd screamed! GET OUT!
  [Eirik lets the Delegate flee in silence, then gestures slowly beside his carved throne.]
  [portrait: EIRIK, sad] ...Sit beside me, Anja. We have a city to move.
  [Anja grips your shoulder like cold iron as she passes — earning deep redemption and Act V Consent!]
```
```
[portrait: EIRIK, neutral] Martial law. Every family south of Tower Two evacuates into Elowen today.
[name: Eirik] Warden Hale — walk with them so Maelis's Thornguard count them fair.
[portrait: JUNO, neutral] I'll walk every mile with them, Thane. Nobody's getting left in the snow.
[Eirik acknowledges your `:war_warning` choice on Frostfang Pass — thanking you if `:warn_isenmar` or `:warn_both`, scowling at rumors if `:warn_ashkaar`, or remaining blind if `:silent`.]
V132 = 7.
```
*(Post-Court Sidequests & Tools open `V132 >= 7`: **HM Rock Climb** at `303` climbers, **Super Rod** at `300` fisher, `EL_BRIDE_TREE_HEART`, `IS_WHITE_STAG`, **`IS_YUKI_HEARTH`** [Froslass Yuki-onna!], **`CB_ANJA_HERD`** [rescuing Anja's stranded Mamoswine calves off broken floes!], `IS_ELEVEN_YEARS` [Old Torstein's Avalugg], `IS_SINKING_QUARTER`, Old Halla's Cetitan Bull Rite at `306` Tally board, AND **Wenlow's urgent Circular note `S174` / `:sq_doctors_cell`**: `"DR CORVIN WAS ARRESTED UNDER THE MANDATE. HELD ON A LAKE SALLOW BARGE. HE SAID NOT TO TELL YOU. I AM TELLING YOU. — WENLOW"`!)*

---

## Day Three — **THE POKÉMON WAR ERUPTS!** (`V122 = 2`, `V132 == 7 → 8`)
```
(Third morning. Every screen in Rimeholt flashes crimson above silent crowds.)
SCREEN: "Catastrophic flash-floods sweep Ossaria's western dunes — Ashkaar camps submerged!"
SCREEN: [portrait: HROTHGAR, angry] Isenmar loosed its sea-titan on sleeping dragon-riders!
[name: Hrothgar] Four hundred of my sons drowned on dry sand! Isenmar will pay in fire!
SCREEN: [portrait: EIRIK, angry] Ashkaar choked our passes and starved our heat! We march east!
SCREEN: [portrait: VOSS, happy] Meridian grieves this tragedy. As neutral partners, we will supply both crowns equally with Synchro-Collars, Field-Amplifiers, and medical logistics.
SCREEN: ◆ ISENMAR AND ASHKAAR AT OPEN WAR ◆
(Down the Sled-Road march Isenmar's Ice/Sea Leviathan hosts — armored glacier-sledges pulled by Mamoswine and Avalugg, flanked by Lapras, Walrein, and Cryogonal storm-weavers glowing with Never-Melt Ice shards! South through Icewall Gate streams Juno's refugee column.)
[portrait: ROOK, neutral] *(pulling his hood up beside you)* Hey — listen. I'm heading south to Zenith.
[name: Rook] Calla Wren tipped a back channel. If Voss rigged Spire's logs, I'm getting footage.
[portrait: ROOK, happy] Tell Tamsin I packed extra socks. See you in Lucent, \PN!
[portrait: JUNO, sad] *(hugging you quickly at the Frostfang fork)* Don't do anything brave without me!
Variable V122 WAR_STATE = 2. V132 = 8.
```

## Ebbmouth Detour (`160/167`) — **The Ebb Guild Strike** (`:ch11_strike`, `V132 == 8 → 9`)
```
(Mill Quay swarms with Ebb Guild dock-crews, partner Pokémon, and Rimeholt refugees. Banners wave: THE EBB RUNS BOTH WAYS — NOT OUR SLEDS, NOT OUR WAR!)
[if TEO_SAVED]
  (Teo perches up the banner pole grinning, clamping nails carefully in his glassed right fingers!)
  [portrait: TEO, happy] \PN! Told Marisol a thousand folks would show if she asked right!
[else]
  (Nailed beneath the banner under rain-glass hangs a smiling photo: "TEO REYES — CARRIED HOME.")
[portrait: MARISOL, angry] Eirik's levy seized forty Guild sleds without a vote!
[name: Marisol] And Meridian drank our river "within tolerance." We cut the Lattice TONIGHT!
(At dusk, dock-crews' Kingler, Crawdaunt, and Gyarados shear the thick Lattice intake cables clean! With a roaring rush, the Ebb reverses — running proudly uphill past turning mill-wheels!)
Variable V108 EBB_STATE = 3. Switch S130 CH11_EBB_STRIKE = ON.
(Headlights crest the coast road: two dozen Directorate troopers advancing behind Synchro-Collared Bastiodon and Electivire units!)
[name: Directorate Foreman] Unlawful obstruction of Mandate conduits! Disperse or face enforcement!
```
**CHOICE `:ch11_strike`**
```
> Stand on the quay line beside Marisol! (stand)
  Script: pf_choose(:ch11_strike, :stand); pbRegisterPartner(:LEADER_MARISOL, "Marisol", 1)
  [portrait: MARISOL, happy] Thought you might, kid. Tides take 'em!
  WARNING: PAST-CAP TAG BATTLE! Directorate Strike Squad fields Lv 65–66 Pokémon (Player Cap: 64)!
  BATTLE: MERIDIAN_AGENT_M "Strikebreaker" & MERIDIAN_DIRECTORATE "Foreman" (Tag, Lv 65–66):
    Strikebreaker: Machamp (65), Honchkrow (65), Bastiodon (66)
    Foreman: Copperajah (65), Magnezone (65), Electivire (66) on :WATER_SURFACE.
  (WIN: The Foreman eyes a thousand determined Guild crews and turns his wagon back: "Infrastructure unrecoverable." Marisol sits with boots in the running river: "You picked a side. I'll remember.")
> Step forward and talk the Foreman down peacefully. (mediate)
  Script: pf_choose(:ch11_strike, :mediate)
  (You calmly explain how live footage of collared Pokémon charging refugees will read in Lumen. The tired Foreman lowers his bullhorn: "Infrastructure under review." Marisol coils rope coldly: "Clever. Polite. You never picked a side once.")
V132 = 9.
```
*(Ebbmouth's eel stall ledger adds: `"THE BOY'S FRIEND (1 EEL, ON THE HOUSE)"`; Sea Grotto `723` open!)*

## The Mast Road (`720/721/728 Stillwater`) → Map 730 Anchorhold (`V132 == 9 → 10`, `V102 = 12`)
```
(Map 720 — Thane's Sled-Road. Armored Mamoswine and Avalugg glacier-sledges rumble east carrying glowing Frost-Plate shard crates; a young ice-scout chews flatbread.)
[name: Ice-Scout] My nan's house sank in the Thaw, so I'm marching on Ashkaar.
[name: Ice-Scout] Doesn't quite follow, does it? Still, everybody's going.
*(Optional Map 728 — Stillwater `:BLEED`: a waterfall frozen mid-drop without turning to ice.)*

(Map 730 — Anchorhold. Iron mooring masts hold bobbing Skyreach airships. At the farthest pier, a Gale Post mail-ship loads sacks furiously beneath a snapping crimson banner!)
BANNER: LARCH SPEAKS TONIGHT.
[name: Gale Post Loader] Hey — the colorless kid! Captain Gale ordered us to get you aboard!
> Board the Gale Post mail-ship.
(Moorings slip! Below, Isenmar's frost-column snakes east toward Ashkaar's smoking dune camps, while south over Elowen's forest winds Juno's refugee line — and far ahead rises Crownhaven's gleaming white wall!)
V132 = 10. V102 STORY_CHAPTER = 12.
QUEST LOG: "Eighteen Roads" — Reach Skyreach (Gym 11 Odessa Gale, Cap 68) and hear Professor Larch's broadcast!
```
