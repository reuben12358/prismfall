# Script: Chapter 9 — "The Forge & The Broken Mask" (Cindervault Gym 7 Brann Holloway → Ironreach Warden Conclave & Interlude II)

> **SUPERSEDED (2026-12-26).** This is the story before the December reboot: do not build, cite or review from it. The built story is `story/50` to `70_REBOOT_SCRIPT_*.md`; the story that ships is v8 (`CANON.md` section 3). See `CANON.md` at the repository root.

> **In the game:** Part A (Cindervault) is **Chapter 8** (`story_ch8.py`; Brann is **Gym 7**, Cap 52) and Part B (Ironreach) is **Chapter 9** (`story_ch9.py`; Kaito is **Gym 8**, Cap 55, fought at the bottom of the Pit after K4). The pre-vote hallway beat is staged at the head of "The Vote" (without the Teo tail: Teo's shafts scene (265, "Somewhere Useful") already plays before the vote in the game). The file keeps its old name so the tools that read it still find it.
> **Levels and caps** in this script are from when it was written (the 12-07 reboot); the game's are in `design/LEVEL_CURVE.md` and `pbs/trainers.txt`.

> **Final playable script** for Chapter 9, closing **Act II — Imprints** (2026-12-07 Story Reboot).
> **Scope — Part A (Ashkaar, Gym 7):** **The Sulfur Road** (`640` Leechman's Walk, `641` Lake Sallow [Surf], `650/651` Scaldwater, `658` Lantern Isle, `652` Pyre Road Oath-Gate), **Cindervault** (`240–249, 254` Forge Terraces, Hearthguild Hall, Slag Ward, `255` Tap Chamber), and **Cindervault Foundry** (`250–253`, **Gym 7 — Brann Holloway**, `:VOLCANIC`).
> **Scope — Part B (Nadir, Gym 8 Kaito Ren — Act II Climax!):** **The Iron Road** (`660` Ashmarch, `661` Ironway, `602` Candle Down, `672` Long Drop), **Ironreach** (`260–265`, **Ironreach Warden Conclave** hosted by **Kaito Ren**, Ironreach's Warden (Gym 8)!, Ironreach Open `K4`, Sable's Plate Splitter attack, **Rowan Ashby unmasked as the Mourner** in `IRON-1`!), and **Interlude II — "The Bride Tree"** (`294`, playable flashback as Rowan).
> **Player Level Cap:** **`56`** (beating Gym 7 Brann Holloway unlocks **Act III Cap `60`**!).
> **Past-Cap Law (Act II+):** **Dr. Quent (`Lv 57–58`)**, **Caldera Multi-Bar Boss (`Lv 58–59`)**, **Kestrel `K4` (`Lv 57–59`)**, **PC + Kestrel vs. Sable + Teo Tag (`Lv 58–60`)**, and **The Mourner Multi-Bar Boss (`Lv 59–60`)** vs. Player Cap `56`!
> **Traveling Crew:** **PC + Juno + Rook + Wenlow** (joined by **Professor Larch** through Cindervault until her Ashmarch farewell!).
> **Sources:** `00_OVERVIEW.md`, `03_CAST.md`, `05_ACT_II.md`, `09_MYSTERIES_FORESHADOWING.md`, `10_CHOICES_ENDINGS.md` (`:ch9_caldera`, `:ch9_lightstone`, `:ch9_teo_sable`, `:ch9_rowan_words`, `GO_LET_THEM_LISTEN`, `GO_PULL_THE_NAIL`), `13_CUTSCENES.md` (`IRON-1`), `15_COMEDY.md` (`"The Hug"` & `"The Bracket"` + Strict No-Jokes Zone for Caldera crisis & Conclave attack), `16_SIDEQUESTS_AND_BONDS.md` (`AS_OCTAVE_TOO_LOUD`, `AS_SEVEN_BOUTS`, `AS_DRUDDIGON`, `AS_ADEQUATE_SWORDS`, `AS_AFRAID_OF_HEIGHTS`, `AS_ASHES`, `AS_TRIAL_OF_TRUTH`, `AS_EGG_RUN`, `NA_PIT_RINGER`, `NA_LAMPLIGHTER_KIDS`, `NA_GARRET`, `CB_KAITO_2`).

## Conventions
- **Portrait Cast:** Juno, Rook, Wenlow, Larch, Brann, Hrothgar (`DOMINAR_HROTHGAR`, 1-portrait), Sigrun, Quent, Wick, Kaito, Kestrel, Rowan, Mourner, Sable, Teo, Marisol, Valen, Hollis, Marchetti, Voss, Calla, Dorian, Tamsin, Sahar, Corvin, Anja, Odessa, Ilsa, Bastian, Ysolde, Magnus, Nyx, Celestine.
- **Plain `[name: X]`:** Oath-Guards, Dominar's Herald, Hammer Zealot, Nell the chalk-girl, Pit Announcer, Pit-Fighters, Envoys, Garret (cameo), all town/route NPCs.
- **Gym Call (Part A only):** `Prismfall.gym_battle(pfm_gym(:LEADER_BRANN), double: false)`. *(In the game Ironreach has Kaito's gym, Gym 8, at the bottom of the Pit after K4: `mapgen/layouts/story_ch9.py`.)*
- **Counter:** `V130` (`CH9_STEP`): `0` Sulfur Road & Larch · `1` Pyre Road Oath-Gate · `2` Cindervault `"The Hug"` & Hrothgar/Sigrun · `3` Caldera Crisis (`Lv 58–59`, `:ch9_caldera`, `:ch9_lightstone`) · `4` Gym 7 Brann won (`Anvil Seal`, Cap `60`) & Chestnut Slip · `5` War Drums Herald & Ashmarch farewell · `6` Ironreach Conclave Roll-Call & Odessa (`HM Fly`) · `7` `"The Bracket"` & `K4` (`Lv 57–59`) · `8` Vote Attack & Tag Battle (`Lv 58–60`, `:ebb_teo` payoff) · `9` Mourner Boss (`Lv 59–60`) & `IRON-1` Unmasking · `10` `:ch9_teo_sable` & `:ch9_rowan_words` · `11` Valen's Summons · `12` Interlude II done (`V101 = 3`, `V102 = 10`).

---

# CHAPTER 9 — "The Forge & The Broken Mask"

**Chapter start:** `V102 = 9`, `V130 = 0`.
`CHAPTER CARD: Chapter 9, "The Forge & The Broken Mask".`

---

## PART A — Cindervault & The Light Stone (`Ashkaar`, Gym 7 · Cap `56`)

### Maps 640, 641, 650/651, 658 — The Sulfur Road & Lake Sallow (`Surf`)
```
(Map 640 — Leechman's Walk. Stilts over black peat marsh. Professor Larch waits on the first landing with her oilskin coat, carpet-bag, and kelp-tea thermos!)
[portrait: LARCH, happy] Well! Look at this whole expedition — Juno, Rook, and Dr. Mott's apprentice!
[portrait: WENLOW, happy] Professor Larch! Corvin sent four crates of burn-salve for Cindervault!
[portrait: LARCH, deadpan] Brann's expecting us. Fair warning: he talks in capital letters, and he hugs.
[portrait: ROOK, neutral] How hard can a hug be?
[portrait: LARCH, deadpan] Make your peace with your ribs now, boy.

(Map 641 — Lake Sallow [Surf] & Map 650 — Scaldwater. Green steaming water edged with yellow sulfur. Hooks `AS_ASHES` in Scaldwater and optional `658` Lantern Isle.)
[name: Bath-Keeper] Springs run hotter every week since Meridian sank Tap Seven into Cindervault's flame.
[name: Hollow Faithful] (wringing cool cloths) Brother Wick went up the mountain ahead of you.
[name: Hollow Faithful] He said Cindervault has a fever — and you don't cure a fever by stoking it.
```

### Map 652 — The Pyre Road: **"Say True"** (`V130 == 0 → 1`)
```
(Black basalt switchbacks under red lacquer banners. At the Ashkaar border stands an Oath-Brazier beside a bronze hand-plinth. In Ashkaar, lying to a Dominion guard is a crime.)
[name: Oath-Guard] Hand on the bronze. Say true or say nothing. Are you here to harm Ashkaar?
> (Hand on the bronze.) No.
  [name: Oath-Guard] True. Walk on.
> (Say nothing.)
  Script: pfm_set(:ashkaar_watched)
  [name: Oath-Guard] Nothing is allowed. Nothing is also noted. Walk on, and be watched.
[name: Oath-Guard] *(to Larch)* And you, Elowen scholar?
[portrait: LARCH, deadpan] I am here to be hugged against my will. Does that count?
[name: Oath-Guard] ...True. Walk on.
[name: Legion Recruit] *(clutching a Trapinch like a baby)* I'm a dragon-rider. I'm terrified of heights.
[name: Legion Recruit] ...I just told you. I can't lie. It's the law. It's awful.
*(Hooks sidequest `AS_AFRAID_OF_HEIGHTS` at the Dragon Roosts, 248!)*
V130 = 1.
```

### Map 243 & 240 — Cindervault: **"The Hug"** & Hearthguild Lore (`V130 == 1 → 2`)
*(Comedy Scene Ch9A `"The Hug"` from `15_COMEDY.md`!)*
```
(A colossal smithy-city terraced inside a volcanic crater! Cooperative Coalossal furnace-teams burn mountain coal at 2,700 degrees while Torkoal puff steady steam-bellows down orange quench-channels. Below on the crater floor squats an iron Meridian building: MERIDIAN TAP NO. 7.)
HONEST SHOP SIGN: "POTIONS (WARM) — WATER (BOILING) — DO NOT COMPLAIN, WE TOLD YOU."
(A giant forge-master with braided iron beard-rings bounds up the caldera stairs two at a time!)
[portrait: BRANN, happy] [emote: exclaim] IMELDA! *(lifts Larch clear off the stone in a booming bear-hug!)*
[portrait: LARCH, panic] Ribs, Brann. Those are my ribs.
[portrait: BRANN, crying] And THIS is the ferry child! So small! Are you feeding them?!
[portrait: LARCH, deadpan] I offer kelp tea.
[portrait: BRANN, smug] Oh, that one? I quenched a forge-blade in it last spring. Best edge I ever got.
[bubble: LARCH, angry, anger] YOU DID WHAT?!
[portrait: WENLOW, happy] Mister Holloway! Doctor Mott sent four crates of cooling salve!
[portrait: BRANN, happy] Bless old Corvin! Put 'em by the Hearthguild door — and brace yourselves.
[portrait: BRANN, neutral] We've got royal company inside. Loud company.
```

### Map 244 — Hearthguild Hall: **Dominar Hrothgar & Sigrun's Debut**
*(Cindervault also hooks Ashkaar board quests: **`AS_OCTAVE_TOO_LOUD`** [Forte & Flareon, Octave 6 of 8], **`AS_SEVEN_BOUTS`**, **`AS_DRUDDIGON`** [`664`], **`AS_ADEQUATE_SWORDS`**, **`AS_TRIAL_OF_TRUTH`** [`247`], and **`AS_EGG_RUN`** [`248`].)*
```
(Behind an iron grille glows a serene white orb: RESHIRAM'S LIGHT STONE. Outside the courtyard snorts a battle-scarred Hydreigon. Inside stands massive Dominar Hrothgar Ashfall in crimson lacquer, glaring across the basalt anvil at Brann.)
[portrait: HROTHGAR, angry] Say true, Holloway! Does Meridian's pipe beneath your floor feed Isenmar's heat-towers?!
[portrait: BRANN, neutral] Aye, Dominar. Under Concordance trade charter, signed by Crownhaven—
[portrait: HROTHGAR, angry] Ashkaar's Flame warms our northern enemies while Isenmar sleds raid Ossaria's wells!
[name: Dominar Hrothgar] Hand over the Light Stone to Pyre Keep! If war comes, Truth flies with Ashkaar!
[portrait: BRANN, angry] The Light Stone belongs to the Hearthguild and the Accord — NOT a war-banner!
[name: Brann] Not while I still have two hands to swing a hammer, Hrothgar!
(A sudden gale sweeps the courtyard doors wide! Red dragon-scales flash outside as a burn-scarred woman with a braided crown of red hair strides cleanly between Hrothgar and Brann — her Salamence folding its crimson wings behind her.)
[portrait: SIGRUN, neutral] Enough, Father. You don't seize an Accord relic on Warden soil.
[portrait: HROTHGAR, angry] Sigrun! You wear the Sovereign's collar even in your own father's house?!
[portrait: SIGRUN, neutral] I wear the Drake Seal, Father. And I remember Ashkaar's oath better than your envoys.
(Sigrun turns sharp, honest eyes onto you, taking your measure in two calm seconds.)
[portrait: SIGRUN, neutral] The Unimprinted challenger Valen wrote about. Smaller than I expected.
[name: Sigrun] Stay out of my father's way today — unless you mean to stand your ground.
SE: FOUR HARSH CALDERA ALARM BELLS RING TOGETHER!
[name: Forge Runner] Warden Brann! Meridian Tap Seven just spiked red! The magma conduit's blowing!
[name: Forge Runner] And there's a Hammer zealot down there clamping a machine onto the main pipe!
[portrait: BRANN, angry] Meridian's pipe AND a Plate Splitter?! Everybody to the Slag Ward — NOW!
V130 = 2.
```

### Maps 249 & 255 — Tap Chamber: **The Caldera Crisis** *(STRICT NO-JOKES ZONE! Past-Cap `Lv 58–59` vs. Cap `56`!)* (`V130 == 2 → 3`)
```
Script: Prismfall.checkpoint
(Deep beneath the Slag Ward, the iron Tap Chamber shakes violently! Orange magma glows behind buckling quartz vents. On the catwalk, giggly Dr. Percival Quent taps a gleaming telemetry tablet beside his hovering Porygon-Z and Magnezone.)
[portrait: QUENT, happy] Fascinating! Look at the harmonic spike, Professor Larch! Just like your old AF 291 math!
[portrait: LARCH, angry] Shut the valves down, Percival! You're pulling the Flame Plate dry!
(At the conduit base, Brother Wick wrestles a wide Lake Sallow sluice hose while a wild-eyed Hammer zealot holds a violet-sparking PLATE SPLITTER clamped straight to the magma pipe!)
[name: Hammer Zealot] One pulse and Zenith never steals Ashkaar's fire again! Help me trigger it, Unimprinted!
> Reach for the Plate Splitter trigger. (Game Over trap!)
  > Really? You'll blow the whole caldera open.
    > Trigger it.
      (Violet light tears the magma pipe clean open. Heat swallows the chamber in one white roar.)
      Script: Prismfall.game_over(:GO_LET_THEM_LISTEN)
      # Epitaph: "They listened. There was no one left to tell."
    > Knock it away!
> Knock the Hammer zealot back from the conduit!
(Wenlow and Rook dive in to wrench the Splitter clear — but the pressure surge has ALREADY maddened the furnace chamber's guardian Pokémon into a roaring molten frenzy!)
```
```
WARNING: PAST-CAP MULTI-BAR BOSS! Magma-Maddened Caldera Surge (Lv 58–59 vs. Player Cap 56)!
BOSS BATTLE (Multi-Bar — 2 Bars): Rampaging MAGMORTAR (58) & Magma-Surged COALOSSAL (59) [Heatran-Echo Pressure!]
Field: :VOLCANIC.
(WIN: The enraged Coalossal and Magmortar subside, their glowing coals cooling from blinding white back to safe forge-orange!)
```
*(The magma pressure gauge still climbs toward red! Three voices shout across the roar:)*
- `[portrait: WICK, neutral] Open the Lake Sallow sluices with me! Cool the shaft cleanly — it'll chill the forges a season, but nobody burns!`
- `[portrait: QUENT, happy] Nonsense! Help me sync my Meridian dampers! Keep the tap lit and the profits flowing!`
- `[portrait: BRANN, angry] To blazes with both! Force the main emergency cutoff — even if Quent's squad tries to stop us!`

**CHOICE `:ch9_caldera`** *(Compatibility alias `:ch8_caldera`)*
```
> Help Brother Wick flood the cooling sluices with Lake Sallow water. (vent)
  Script: pf_choose(:ch9_caldera, :vent); V110 = 1
  (Steam roars across the chamber — :VOLCANIC shifts to :ASHEN_WASTE! The lower Slag Ward is saved cleanly; Cindervault's forges cool for a season. +2 Harmony, +2 Hollow.)
> Help Dr. Quent engage Meridian's brass dampers to keep the tap running. (dampers)
  Script: pf_choose(:ch9_caldera, :dampers); V110 = 2
  (Hammer zealots rush the valves — PC + Quent repel them! Forges stay roaring, but Emberfall's Bleed expands and Hrothgar's fury boils over. +2 Meridian.)
  BATTLE (Tag w/ Quent): Hammer Zealot Squad (Lv 57–58) on :VOLCANIC.
> Force Meridian's emergency shutdown lever — right through Dr. Quent! (shutdown)
  Script: pf_choose(:ch9_caldera, :shutdown); V110 = 0
  [portrait: QUENT, angry] Oh, Imelda, you taught this one terribly! Magnezone — Porygon-Z — hold the lever!
  WARNING: PAST-CAP ADMIN CLASH! Dr. Percival Quent fields Lv 57–58 Pokémon (Player Cap: 56)!
  BATTLE: MERIDIAN_QUENT "Dr. Quent" (Magnezone 57, Klinklang 57, Electrode 57, Rotom-Heat 57, Reuniclus 58, Porygon-Z 58) on :VOLCANIC.
  (WIN: You slam the red cutoff lever down yourself! The tap dies cleanly. Brann roars with pride — and Dominar Hrothgar marks your courage!)
```
*(Back in Hearthguild Hall, Hrothgar's envoys move toward the Light Stone in the chaos until Sigrun steps squarely in front of the grille and looks to you.)*

**CHOICE `:ch9_lightstone`** *(Compatibility alias `:ch8_lightstone`)*
```
> Leave Reshiram's Light Stone under Brann's Hearthguild lock. (hearthguild)
  Script: pf_choose(:ch9_lightstone, :hearthguild)
  [portrait: BRANN, happy] Right where it's sat for three hundred years. Thank you, kid.
> Place the Light Stone under neutral custody with Sigrun at Wyrmrest! (wyrmrest)
  Script: pf_choose(:ch9_lightstone, :wyrmrest)
  [portrait: SIGRUN, shocked] ...You'd trust me with it?
  [portrait: BRANN, neutral] ...Aye. If anyone in Ashkaar keeps her oath, it's Sigrun.
  (+2 Sigrun; seeds DOMINAR_SWAYED for Act V!)
> Support Dominar Hrothgar's claim to guard Ashkaar's Flame. (dominar)
  Script: pf_choose(:ch9_lightstone, :dominar)
  [if :ch9_caldera == :dampers] Script: pfm_set(:ruin_seed_caldera)  # silent Ruin seed
  [portrait: BRANN, sad] ...So be it. Don't expect my forge to sing for war banners. (-Brann Act V Consent!)
Switch S120 CH9_CALDERA_DONE = ON. V130 = 3.
```

### Maps 250–253 — Cindervault Foundry (**Gym 7 — Warden Brann Holloway**, Cap `56`, `:VOLCANIC`) (`V130 == 3 → 4`)
```
(Giant anvil platforms suspended over magma rivers cooled by Torkoal steam-valves.)
[portrait: BRANN, happy] You held this mountain together today, \PN!
[name: Brann] Now let's test your steel at my real anvil — full heat, six against six!
```
```
BATTLE: LEADER_BRANN "Warden Brann" (Single Battle — Cap 56 — LOCKED 6-MON TEAM)
  Torkoal (53) · Arcanine (54) · Camerupt (54) · Ceruledge (55) · Magmortar (55) · Ace: Coalossal (56)
Field: :VOLCANIC.
Ace Line (sending out Coalossal):
  [portrait: BRANN, happy] Two thousand seven hundred degrees of Ashkaar mountain! Burn bright, Coalossal!
LoseText: "BWAHAHA! Now THAT'S a tempered edge!"
```
```
(WIN:)
[portrait: BRANN, happy] Eight seals! You've earned the Anvil Seal — and every ounce of heat behind it!
(Received: ANVIL SEAL — Badge 8! Player Level Cap raised to 60 for Act III!)
(Received: TM35 Flamethrower!)
SE: The Meridian Badge Case rings EIGHT rich harmonic notes — almost a full octave!
```
**EV "Roasted Chestnuts"** (Hearthguild fireside that evening — Brann's Slip!)
```
(Nightfall. Brann roasts chestnuts on his forge shovel, three mugs of spiced cider deep, chatting with Larch while Juno, Rook, and Wenlow doze near the hearth.)
[portrait: BRANN, sad] Old Valen... tough as iron at the AF 280 Festival. Still wears that Crown like a yoke.
[name: Brann] Funny thing, Imelda. After that accident ten years back... he asked me to reset the Crown's stone.
[name: Brann] Handed me the prongs myself. And I swear on my anvil...
[name: Brann] The stone was smaller than it should've been. Clean chip missing right out of the heart.
SE: A sharp, colorless THROB pulses beneath your sternum — making you catch your breath!
(Larch lowers her mug, eyes locking onto your hand pressed instinctively against your coat.)
[portrait: LARCH, neutral] *(quietly, at the door)* You flinched when he said "smaller."
[name: Larch] I have a notebook full of your nothings, \PN. They're starting to rhyme.
V130 = 4.
```

### Map 240 — Morning War Drums & Ashmarch Farewell (`660`, `661`, `602`, `672`) (`V130 == 4 → 5`)
```
(Dawn in Cindervault Square. Massive red war-drums boom up the Pyre Road as Dominar Hrothgar's Herald rides in atop a Rapidash.)
[name: Dominar's Herald] By the Dominar of Ashkaar! Say true, and hear true!
[name: Dominar's Herald] From this hour, the eastern passes are shut to Meridian's rails, taps, and soldiers!
[name: Dominar's Herald] Ashkaar's Flame shall no longer warm Isenmar's beds!
[name: Dominar's Herald] Say true: this is not war. ...It is the door to it.
Switch S121 CH9_WAR_DRUMS = ON. V122 WAR_STATE = 1.
[portrait: BRANN, sad] Valen's summoned all eighteen Wardens to Ironreach. A full Conclave.
[name: Brann] Head west down the Ashmarch and drop into Nadir. I'll meet you at Kaito's Pit.
```
```
(Map 660 — The Ashmarch. At the first mile-fort, Professor Larch stops with her carpet-bag.)
[portrait: LARCH, neutral] I'm not coming down to Ironreach, kids.
[name: Larch] I have a report I started in AF 292. Eight years late — and it's time Velmora heard it.
[name: Larch] Going north to a Warden with a transmitter who never does what she's told.
[portrait: LARCH, angry] Listen to Lecture Eleven: if Ironreach starts humming wrong, WALK AWAY!
(Received: KELP TEA BAG.)
[portrait: LARCH, sad] Look after Juno down there. She's going to need steady friends.
(Larch walks east without looking back. Across Map 661 Ironway and Map 602 Candle Down — where every cairn now holds a THIRTEENTH red Ashkaar candle, and the innkeeper remarks on the polite Grass Warden with a bandaged LEFT palm — you reach Map 672 The Long Drop and rattle down the iron shaft-cage into Nadir!)
V130 = 5.
```

---

## PART B — ACT II CLIMAX: The Ironreach Warden Conclave (`Nadir`, Gym 8 Kaito Ren)

### Maps 260 & 263 — Ironreach & The Iron Pit: **Hosted by Kaito Ren, Ironreach's Warden (Gym 8)!** (`V130 == 5 → 6`)
```
(Aurel-era mine shafts carved into roaring amphitheater galleries lit by iron lanterns! Down on the chalk center floor stands Ironreach's Warden — KAITO REN, transferred back to Nadir to keep Ironreach's peace! Beside him trots his RIOLU — taller now, battle-scarred, eyes bright!)
SE: `Pokemon.play_cry(:RIOLU)`! Riolu bounds straight over and presses its paw eagerly against your knee, tail wagging hard!
[portrait: KAITO, happy] Eight seals already. Good stance, \PN. You kept standing back up.
[name: Kaito] Welcome to Ironreach Pit. No Gym test here — you earned my Promise Seal on the coast.
[name: Kaito] Today I'm just keeping eighteen Wardens from tearing a mine shaft apart.
```
*(Optional Companion Bond Quest **`CB_KAITO_2` — "The Heavy Latch"**: speak to Kaito in the lower gallery at night before the vote! During a friendly spar with Riolu, a heavy iron mineshaft gate clangs shut down the corridor — **Riolu instantly freezes, ears pinned flat, letting out a sharp terrified whine!** Kaito's jaw locks; he almost speaks the word "Marrowgate," then wraps his hand tight around his belt: `"A fist is a promise. Never seal a door you can't bear to open again."` Unlocks `+2 Kaito` and bonus Ch13 Tribunal dialogue!)*
*(Ironreach Gutter Book sidequests **`NA_PIT_RINGER`** and **`NA_LAMPLIGHTER_KIDS`** also open at Map `260` before the vote!)*

**EV "The Conclave Roll-Call"** (`263`, Pit Galleries — Full 18-Warden Reunion!)
```
(All eighteen Warden banners hang around the colossal stone Pit! Sovereign Valen Corrigan enters in white robes — grey left glove immaculate — and pauses half a beat. Across the table, KAITO REN and BRANN HOLLOWAY exchange a silent, razor-tense glance.)
(Chancellor Ambrose Hollis taps the brass gavel; Meridian Chairman Aurelian Voss and aide Calla Wren watch quietly from the observers' box.)
- [portrait: TAMSIN, blush] *(hurrying over to Rook, squeezing his hand once)* You actually packed a real coat!
- [portrait: ROOK, happy] *(grinning, holding up his plain sleeve)* No cameras. Still wearing your advice, though.
- [portrait: DORIAN, happy] Darling! Eight seals! Show me that Duneholt Rubbing before curtain!
- [portrait: MARISOL, neutral] Good to see you, kid. ...Wenlow? Tides take it, look at you in a medic's bag!
- [portrait: WENLOW, happy] Captain Marisol! Have you seen Teo? Corvin heard he's down in Nadir!
- [portrait: MARISOL, sad] Not yet. If you spot my idiot brother, tell him his sister isn't mad. Just scared.
- (At the Verdance bench, UNCLE ROWAN hugs Juno warmly. His LEFT palm is wrapped in white linen, and his Warden's ring finger is bare!)
- [portrait: JUNO, neutral] Uncle Rowan! Your hand — and where's your Warden ring?
- [portrait: ROWAN, happy] Scalded the palm on a stubborn kettle, sweetheart. Ring's just being resized.
- (In the observers' gallery, ANJA SORREL and Hrothgar's envoy nearly come to blows over Isenmar's frozen lakes — while Prince-Elector Kassan's smooth envoy quietly slips BOTH their waxed signatures into a folder marked THE ELECTOR'S LEASE!)
- (First sightings across the benches: pale YSOLDE ASHGRAVE beside her lantern, silk-draped NYX CALLOWAY smirking over a milk cup, barefoot CELESTINE AUBADE smiling in riddles, ear-muffed ILSA MARR stepping away when Valen speaks, and selectively half-deaf BASTIAN ORE chewing a ginger biscuit!)
- (Overhead, a gleaming steel Corviknight skiff swoops straight over the Pit rim! Aviator-goggled ODESSA GALE leaps cleanly onto the rail and tosses a rolled manual straight into your hands!)
- [portrait: ODESSA, happy] Express delivery from Skyreach! HM Fly — courtesy of a Warden who hates stairs!
- [name: Odessa] Don't tell Hollis I parked on his skylight. Keep your head down tonight, kid!
(Received: HM FLY!)
V130 = 6.
```

### Map 263 — The Ironreach Open: **"The Bracket"** & Rival Clash **`K4`** (`Lv 57–59` vs. Cap `56`!) (`V130 == 6 → 7`)
*(Last warm laugh before the STRICT NO-JOKES ZONE — `15_COMEDY.md` Ch9B!)*
```
(Before the evening Conclave vote, Kaito opens the traditional Ironreach Open pit bracket. Chalk-girl Nell holds the giant slate beside Kaito.)
[portrait: KAITO, neutral] Names for the Open bracket.
[portrait: JUNO, happy] Team Compost!
[portrait: KESTREL, angry] [emote: anger] It's a SINGLES bracket!
[portrait: KAITO, deadpan] Team Compost. Two entrants. A fist is a promise. So is a form.
(Nell flips the giant Pit scoreboard to read: KESTREL VANE [TEAM COMPOST].)
[portrait: KESTREL, crying] [emote: sweat] My mother was a Warden.
```
*(Undercard pit-fights: Pit Brawler Dunmore, Crush Kin Ysa, Old Gristle — Lv 54–56 — leading straight to the roaring Pit Final against Kestrel!)*
```
(Ten thousand spectators roar as you and Kestrel step onto the center chalk ring. Doublade chimes sharply out of its scabbard, twin blades humming!)
[portrait: KESTREL, neutral] Ten thousand eyes. Every Warden in Velmora watching from the rails.
[name: Kestrel] Let's show them what Team— I mean, what REAL trainers fight like!
```
```
WARNING: PAST-CAP RIVAL CLASH! Kestrel Vane fields Lv 57–59 Pokémon (Player Cap: 56)!
BATTLE: RIVAL_KESTREL "Kestrel" (K4 — Full 6-Mon Team — Past-Cap Lv 57–59!)
  Staraptor (57) · Weavile (57) · Scizor (58) · Counter-Starter (58) · Zweilous (58) · Ace: Doublade (59)
Field: :COLOSSEUM.
Ace Line (Doublade clashes wildly as Kestrel grips the air):
  [portrait: KESTREL, angry] Don't hold back now, Doublade! Win this ring!
LoseText: "Keep the title. I'm not here for a title."
```
```
[WIN: The Pit erupts! Kaito nods in quiet approval and tosses you the OPEN CHAMPION'S CHALK.]
```

### EV "NEW — Pre-Vote Hallway Beat: Quiet Dread & Three Old Friends" (Map 263, Ironreach Upper Gallery)
```
[Evening bells toll once across the mine dome—fifteen minutes until Hollis calls the Conclave Mandate vote. Outside the roaring gallery stands a dim timber-propped alcove lit by a single oil lamp.]
[Kestrel leans back against the cool rock wall wiping Pit chalk off his palms. Juno pauses two steps away holding two paper cups of warm cider—expecting him to snap. He doesn't.]
[portrait: KESTREL, sad] ...Don't hand me another tart, Hale. Just stand there a minute.
[portrait: JUNO, neutral] ...Okay. Here—hold the warm cup anyway. Your hands are freezing.
[Kestrel stares down into the steam. For once, every sharp defense drops clean off his face.]
[portrait: KESTREL, sad] You heard the pit rumors. The Mourner's supposed to be in Nadir tonight.
[name: Kestrel] I've spent six years chasing a coat and a whisper across three kingdoms...
[name: Kestrel] What if I pull that bark mask off tonight, Juno—and it IS my mother, and she looks straight through me like I'm a stranger?
[portrait: KESTREL, sad] ...Or what if it isn't her at all, and I wasted six years yelling at nobody?
[Juno looks down toward the Conclave bench far below—where Uncle Rowan sits flexing his bandaged left palm in the lantern light—and her voice trembles.]
[portrait: JUNO, sad] ...I don't know which one hurts worse, Kestrel. Not finding who you loved—or finding out they were standing right beside you wearing a lie.
[portrait: KESTREL, neutral] [glancing sideways at her wreath, voice unexpectedly gentle] Hey. Whatever happens in that vote tonight... keep your head behind the stone rail, all right?
[portrait: JUNO, sad] ...Deal. Don't do anything reckless without us, okay?

[Ten paces further down the shadowed Warden corridor, three unmistakable voices cut low and razor-sharp behind an iron pillar—BRANN HOLLOWAY, KAITO REN, and SOVEREIGN VALEN CORRIGAN.]
[portrait: BRANN, angry] Don't give me Concordance paragraphs, Valen! You brought a fifteen-year-old into this mine shaft so Hollis can wave their scar in front of seven crowns!
[name: Brann] You haven't even told that child what that grey glove on your left hand hides—or what sitting in your chair is doing to your ribs!
[portrait: VALEN, sad] Lower your voice, Brann. I summoned them to Verdance so they see the truth with open eyes—not through Voss's pamphlets.
[portrait: KAITO, angry] And the Mandate vote tonight? Handing Meridian security authority over every lower ward in Velmora?
[name: Kaito] Fifteen years ago in AF 285 you told me one iron order would hold the Accord together, Valen.
[name: Kaito] My Riolu still wakes shaking at midnight whenever a latch slams! Don't hand Aurelian Voss the keys to every door we swore to guard!
[Valen stops dead. Under the oil lantern, his shoulders slump like a man carrying a roofbeam that has been groaning for thirty years.]
[portrait: VALEN, sad] You think I like sitting ten feet from Aurelian Voss while my two oldest friends look at me like a jailer, Kaito?
[name: Valen] The northern ice is thinning, Ashkaar's riders are sharpening lances on Ossaria's dunes, and the Crown is cracked down its heart!
[portrait: VALEN, neutral] Give me a door that stays shut without a Mandate, Kaito—and I'll tear Hollis's motion up on the floor myself!
[Kaito's wrapped fists clench silently. Brann exhales a long, heartbroken puff of forge-smoke and turns his face away.]
[portrait: BRANN, sad] ...Stars help us both, old friend. You're starting to sound like Voss.

[Down on the lower gallery steps, Wenlow suddenly darts back toward you, pointing frantically toward the rusted mine gate beneath the arena!]
[portrait: WENLOW, shocked] Wait—guys, that's TEO! Teo just ducked straight under the Pit toward the Old Aurel Shafts!
V130 = 7.
```

### Map 265 — The Old Aurel Shafts: **Teo & `GO_PULL_THE_NAIL`** *(STRICT NO-JOKES ZONE BEGINS!)*
```
[Below the arena galleries, dusty Aurel-era mine timbers groan. Wenlow catches up to his childhood friend Teo Reyes carrying a cracked Hollow pack.]
[portrait: WENLOW, panic] Teo! What are you doing down here?! Your sister's upstairs!
[portrait: TEO, sad] Wenlow?! Get back to the main hall — NOW! Sable says we're just cutting the power lamps—
[if standing(:HOLLOW) >= 4]
  Script: Prismfall.checkpoint
  [From a dark side-tunnel steps SABLE, holding a humming obsidian PLATE SPLITTER.]
  [portrait: SABLE, smug] Unimprinted! You can walk right into the Fist Plate's Bleed untouched.
  [name: Sable] Plant this Splitter on the reliquary for us. Pull the nail out of the accord.
  > Take the Plate Splitter and plant it in the Bleed. (Game Over trap!)
    > Really? Ten thousand people are seated right above you.
      > Plant it.
        [The Fist Plate fractures at your touch. The entire mine roof folds inward in blinding crystal.]
        Script: Prismfall.game_over(:GO_PULL_THE_NAIL)
        # Epitaph: "You pulled the nail. The whole house came down."
      > Refuse!
  > Refuse and shove past her!
```

### Maps 263 & 264 — **THE ATTACK, TAG BATTLE (`Lv 58–60`) & UNMASKING (`IRON-1`)** (`V130 == 7 → 10`)
*(STRICT NO-JOKES ZONE! Zero emotes, zero bubbles!)*
```
BGM: cuts dead!
[Up in the Iron Pit, Chancellor Hollis calls the vote to expand Meridian's Mandate realm-wide — AND EVERY LAMP IN THE PIT SNAPS BLACK!]
SE: Feedback shriek across the brass horns! SABLE'S voice blasts across ten thousand screaming spectators!
[portrait: SABLE, smug] Voting to hand Nadir to Meridian?! Allow the Hammer to cast the deciding vote!
[A red-violet alarm strobe ignites around the central FIST PLATE RELIQUARY on the upper ring — clamped inside a pulsing obsidian PLATE SPLITTER!]
[portrait: KAITO, angry] Evacuate the lower stands! Wardens — shield the galleries!
[Sable drops onto the Pit floor flanked by Hollow Admin CAPTAIN BRISK and Hammer porters to seal the reliquary stair — while Teo moves with the upper scaffolding crew! Kestrel vaults straight to your left shoulder, Doublade flaring blue!]
[portrait: KESTREL, angry] That's not him. That's NOT the Mourner. That's the Hammer.
[name: Kestrel] With me. Now. Don't argue.
[portrait: SABLE, happy] Oh, it's the walking one, and the Vane boy.
[name: Sable] This is going to be a lovely story afterward. I'll tell it on every screen in Velmora.
[Captain Brisk steps evenly beside her, brass oil-lighter clipped to his coat, eyes hollow and steady.]
[name: Captain Brisk] Until they listen.
[name: Captain Brisk] Lowlight had nine hundred street lamps. I lit forty of them every night, for eleven years.
[name: Captain Brisk] The Shatter put every one of them out. Meridian sent us a form.
```
```
WARNING: PAST-CAP TAG BATTLE! Sable & Captain Brisk field Lv 58–60 Pokémon (Player Cap: 56)!
TAG BATTLE: PC + KESTREL (Scizor 58, Counter-Starter 58, Doublade 59)
        vs. HOLLOW_SABLE "Sable" (Weavile 58, Toxicroak 59, Drapion 60)
          + HOLLOW_ADMIN "Captain Brisk" (Ariados 58, Skuntank 58, Krookodile 59)
Field: :COLOSSEUM. *(Canon-aligned with mapgen/layouts/story_ch9.py — Weak Spot #6 resolved!)*
```
**[DELAYED ACT I CHOICE PAYOFF — `:ebb_teo` (Feeding Directly Into `:ch9_teo_sable`)!]**
```
[As Sable & Brisk fall back beneath a collapsing half-gallery, the Splitter's violet whine shakes the upper scaffolding right above Juno, Marisol, and Wenlow!]
[if :ebb_teo == :cover || :ebb_teo == :talk_down]
  [On the upper catwalk, TEO freezes staring at the pulsing obsidian clamp — his hand dropping off his belt.]
  [portrait: TEO, shocked] Wait — Sable! You told us that was a lamp-breaker! That's a PLATE SPLITTER!
  [name: Teo] My sister's in those stands! Wenlow's right there!
  [portrait: SABLE, smug] Acceptable margin, dock-boy. Keep moving!
  [portrait: TEO, angry] Like hell! Sharpedo — Golisopod — clear the upper stair! Get the crowd back!
  [Teo breaks ranks straight toward the shaking scaffolding to pull dock-folk clear — just as a heavy steel tie-beam shears loose above him!]
[else]
  [Teo holds the upper catwalk bitterly beside the retreating Hammer crew until the collapsing gallery drops a steel beam across his path!]
[WIN: Half the gallery stair collapses in dust; Kestrel vaults ahead shouting for you to climb while Dr. Corvin Mott sprints over the rubble to patch your team up before the reliquary!]
[portrait: CORVIN, deadpan] Hold still. I'm not asking.
[name: Corvin] There. Now go and get hurt somewhere else.
V130 = 8.
```

#### Map 264 — The Reliquary Upper Ring: **The Mourner Boss (`Lv 59–60`) & Cutscene `IRON-1`**
```
[At the pulsing Fist Plate reliquary stands THE MOURNER — ash-bark mask glowing in violet strobe light, tearing desperately with bandaged left fingers at the Splitter's steel clamp! Two Hammer grunts lie bound in thick Trevenant roots beside him!]
[portrait: MOURNER, angry] Not now — you don't understand! She locked the timer — GET BACK!
[portrait: MOURNER, sad] Stay off the ring, child! If this blows, I can't hold the wave AND fight you!
```
```
WARNING: PAST-CAP MULTI-BAR BOSS! The Mourner fields Lv 59–60 Pokémon (Player Cap: 56)!
BOSS BATTLE (Multi-Bar — 2 Bars): HOLLOW_MOURNER "The Mourner"
  Shiftry (58) · Cacturne (58) · Gourgeist (59) · Abomasnow (59) · Breloom (59) · Ace: Multi-Bar TREVENANT (60)
Field: :COLOSSEUM. *(Trevenant fights defensively with Protect after Bar 1 — buying seconds to wrench the Splitter!)*
LoseText: "Not now — you don't understand — get BACK!"
```
```
=== CUTSCENE: IRON-1 — THE BROKEN MASK & STARTER BEAT 3 (In-Engine Sakuga v4, NO-JOKES ZONE) ===
CUTSCENE: pfm_cutscene(:CH09_ROWAN_UNMASKING_SAKUGA)
[The Plate Splitter reaches critical pitch and DETONATES HALF THE FIST PLATE'S IMPRINT!]
SE: Cathedral-loud glass shatter + 7 px shake! Field flips :COLOSSEUM -> :BLEED!
[A jagged tidal wave of razor crystal races straight across the Pit floor toward the lower front row — where JUNO throws her arms protectively over chalk-girl Nell!]
[portrait: ROOK, panic] JUNO! GET BACK!
[THE MOURNER vaults straight off the reliquary step between Juno and the crystal surge! His towering TREVENANT plunges its roots straight through solid stone, unleashing Wood Hammer and an interlocking timber barrier that shatters the crystal wave!]
[One stray crystal lance ricochets cleanly across the Mourner's ash-bark mask.]
[In slow motion, a white crack splits the mask down the bridge of the nose — both halves tumble onto the chalk floor beside a single crushed Verdance lily.]
BGM: ABSOLUTE SILENCE. Ten thousand voices go dead quiet.
[Revealed beneath the broken mask, bleeding and half-glassed along the shoulder, stands UNCLE ROWAN ASHBY.]
[Beside you, KESTREL drops straight to his knees — staring at a man who is NOT his mother.]
[portrait: KESTREL, sad] ...It's not her.
[if :ch7_kestrel_rumor == :warn]
  [name: Kestrel] ...You said it might not be. I hate that you were right.
[Three paces away in the chalk dust, JUNO collapses onto her knees beside the cracked bark halves, trembling violently from head to toe.]
[portrait: JUNO, crying] ...Uncle Rowan?
[FOREIGN NULL STARTER BEAT 3: Unbidden, your foreign Starter steps quietly out into the drifting crystal dust, lowers its head, and gently nudges collapsed Juno's shaking hand with its nose—anchoring her while the Pit reels around them.]
[Two paces away behind kneeling Kestrel, his DOUBLADE hovers utterly motionless in the chalk haze—neither lunging nor flinching—blue sashes hanging dead still as it watches your Starter comfort Juno in complete silence.]
Switch S124 CH9_UNMASKED = ON. V130 = 9.
```

#### **MAJOR ACT II CHOICE — `:ch9_teo_sable`** (Smoke & Bleed Dust on Upper Ring `264`)
```
(Through the swirling crystal dust, two crises unfold ten seconds apart:)
(LEFT — inside the rising Bleed edge, collapsed scaffolding pins TEO REYES by the leg as Wenlow strains desperately to lift the beam, glass creeping up Teo's fingers!)
(RIGHT — at the hidden Meridian service lift in the rock wall, SABLE sprints for the closing iron grille, a glowing brass Meridian Special Accounts comm-device clipped openly to her belt!)
(You only have time to reach ONE.)
```
**CHOICE `:ch9_teo_sable`**
```
> Rush into the Bleed with Wenlow to pull pinned Teo free! (save_teo)
  Script: pf_choose(:ch9_teo_sable, :save_teo); pfm_set(:TEO_SAVED, true)
  (You step untouched into the glowing glass dust, heave the steel beam off Teo's leg beside Wenlow, and drag him out into Marisol's shaking arms! Teo's fingers are faintly frosted with glass, but he breathes!)
  [portrait: WENLOW, crying] I've got him! Marisol — he's alive!
  [portrait: MARISOL, crying] Thank you... tides bless you, \PN. (+4 Marisol, +3 Wenlow!)
  (Across the ring, the Meridian lift grille slams shut behind Sable — she escapes clean without dropping evidence!)
> Chase Sable to the Meridian lift and take her proof! (chase_sable)
  Script: pf_choose(:ch9_teo_sable, :chase_sable); pfm_set(:TEO_SAVED, false); pfm_set(:IRONREACH_EVIDENCE, true)
  (You sprint down the rock tunnel and intercept Sable at the closing grille!)
  BATTLE: HOLLOW_SABLE "Sable" (Rear-guard — Drapion 60) on :CAVE.
  (WIN: You wrench the brass comm-device clean off her belt before the lift drops! Static crackles aloud:)
  SE: Voice over comm-device: "Kroll, report! Is the Conclave locked down?!"
  (Received: Key Item — MERIDIAN COMM-DEVICE! Instant proof of Meridian's false flag for Ch13's Tribunal!)
  (When you return to the ring, Wenlow is sobbing over a still crystal figure beneath the beam — Marisol kneeling silently beside her brother's glass hand. Teo is gone. -3 Marisol, -2 Wenlow.)
```

#### Map 263 — **Mandate Jurisdiction & Sovereign Valen's Summons** (`V130 == 9 → 11`)
```
(Meridian Security Directorate squads march down in iron lockstep behind Synchro-Collared Bastiodon and Magnezone. Chancellor Hollis declares realm-wide Mandate jurisdiction by acclamation; Commander Marchetti locks Rowan into an Imprint-dampening stretcher-cage.)
(Juno sits numb in the chalk dust beside you, clutching the broken half of the ash-bark mask.)
[portrait: JUNO, crying] Don't say anything. Just... don't go.
(As the stretcher passes, Rowan turns his bruised face toward you. The Directorate squad halts in surprise.)
```
**CHOICE `:ch9_rowan_words`**
```
> "Why?" (why)
  Script: pf_choose(:ch9_rowan_words, :why)
  [portrait: ROWAN, neutral] Ask the Drowned Crown.
> "I'll look after Juno." (look_after)
  Script: pf_choose(:ch9_rowan_words, :look_after)
  [portrait: ROWAN, sad] I know. That's why I'm not afraid. (+2 Rowan, +1 Juno!)
> ... (silent)
  Script: pf_choose(:ch9_rowan_words, :silent)
  [portrait: ROWAN, neutral] You saw what I saw in Lowlight, didn't you? (+1 Rowan!)
```
```
(The lift cage rises into the dark rock with Rowan inside. Switch S123 CH9_CONCLAVE_DONE = ON. V130 = 10.)
(Slow footsteps crunch across the ruined Pit floor. Sovereign VALEN CORRIGAN descends alone into the glowing Bleed crater — stopping five paces from you.)
(Glittering crystal dust from the Fist Plate slides harmlessly off your shoulders without marking your skin.)
[portrait: VALEN, neutral] ...
[portrait: VALEN, sad] Come to Verdance.
[name: Sovereign Valen] There's a seat to fill — and I think you should see what it costs.
(Valen turns toward the cage-lift. Brann follows him — then pauses at the Pit's rim and looks back at you with pure, unspoken grief.)
[portrait: NYX, neutral] *(from the shadowed gallery above)* Everything has a price, sweetheart. Yours just went up.
V130 = 11.
```
*(Optional Cameo Hook: **`NA_GARRET` — "Two Lucarios"** opens in the lower Pit shafts `265` after `S123`!)*
*(At Map `261` Ironreach Pokémon Center that night, the Velmora Gazette broadcasts the Mandate expansion and sightings of an unidentified citizen walking unharmed in the Bleed. Sleeping triggers Interlude II!)*

---

## Map 294 — **INTERLUDE II — "The Bride Tree"** *(Playable Flashback as Rowan Ashby!)* (`V130 == 11 → 12`)
```
V119 INTERLUDE_ACTIVE = 2. (Playable as Rowan Ashby! Party swapped to Rowan's 6-mon Warden team: Shiftry, Cacturne, Gourgeist, Abomasnow, Breloom, Trevenant. No scripted battles.)
TEXT (white on black): Five days earlier. Verdance Heartgarden.
(Dawn in Verdance's terraced walled garden. Bees hum through sunlit roses. At the center stands a living tree shaped unmistakably like a woman with raised arms in endless pink-and-white blossom — Aunt Elin, the Bride Tree. Rowan's LEFT palm is bandaged in white linen. He lifts the watering can with his right hand.)
```
- **THE BRIDE TREE (inspect):**
  ```
  [portrait: ROWAN, neutral] Morning, love. The roses are coming in again by the east wall.
  [name: Rowan] They don't stop, love. Never stop. Neither do you.
  (One pink blossom detaches gently and drifts onto the back of his bandaged hand. Elin's blossoms NEVER fall. This one did.)
  [portrait: ROWAN, shocked] ...You've never done that before.
  ```
- **TREVENANT (inspect — the Ch1 rescued Phantump, fully grown!):**
  ```
  [portrait: ROWAN, happy] Look at you. In spring you couldn't die and couldn't grow. Now look.
  (Trevenant reaches gently into the Bride Tree, plucks one white lily, and lays it in his hand.)
  [portrait: ROWAN, sad] ...Thank you, old friend.
  ```
- **THE POTTING SHED (inspect):**
  ```
  (On the bench sits a sealed envelope: "To the Sovereign of the Accord. From the Warden of Verdance.")
  (Rowan twists his plain Warden's Ring — holding its tiny colorless Crown-chip — hard over his knuckle and drops it inside the testament.)
  [portrait: ROWAN, sad] A mask can't hide a Warden's ring. And if I don't come back...
  [name: Rowan] It belongs on somebody who'll stay.
  (He writes beneath the address: "She's ready. She doesn't know it." — and posts it at the garden gate.)
  ```
- **THE SUNKEN GROVE STAIR (inspect, final):**
  ```
  (Below shines the Meadow Plate nestled warm inside the Bride Tree's roots. Rowan pulls the ash-bark mask from his satchel — one carved white lily across the cheek — and folds it lily-side inward inside his coat.)
  [portrait: ROWAN, sad] One more. Then I'll find the other way. I promise.
  [name: Rowan] *(to the tree)* I promise, love.
  (Behind him on the Bride Tree's branch, where the single blossom fell, a fresh bud opens.)
  TITLE CARD: END OF ACT II — IMPRINTS.
  V119 = 0. V130 = 12. V101 STORY_ACT = 3. V102 STORY_CHAPTER = 10.
  CHAPTER CARD: Chapter 10, "The Bloom That Won't Die" (ACT III · FAULT LINES — Cap 60!).
  ```

---

## Sidequests & Map Events Checklist (Chapter 9 — `12` Quests)
1. **`AS_OCTAVE_TOO_LOUD`** (`Map 240` Cindervault Crucible): Eevee Octave 6 of 8 — Forte & `Flareon`.
2. **`AS_SEVEN_BOUTS`** (`Map 240` Crucible): Seven-round Ashkaar honor gauntlet.
3. **`AS_DRUDDIGON`** (`Map 664` Cinderhorn Lava Tubes): Calm the territorial Druddigon blocking ore carts.
4. **`AS_ADEQUATE_SWORDS`** (`Map 240` Market): Ashkaar's painfully honest blacksmith sign quest.
5. **`AS_AFRAID_OF_HEIGHTS`** (`Map 248` Dragon Roosts): Help the brutally honest Trapinch recruit pass inspection.
6. **`AS_ASHES`** (`Map 650` Scaldwater): Carry an Ashkaar smith's family urn back to Cindervault.
7. **`AS_TRIAL_OF_TRUTH`** (`Map 247` Hall of Oaths): Pass the Oath-Brazier's test (`S120`).
8. **`AS_EGG_RUN`** (`Map 248` Dragon Roosts): Deliver a warm dragon egg across Cindervault's terraces.
9. **`NA_PIT_RINGER`** (`Map 260` Ironreach): Expose a fixed pit-fight using Synchro-Collar boosts.
10. **`NA_LAMPLIGHTER_KIDS`** (`Map 260` Ironreach): Escort Nadir's tunnel lamplighters safely past wild Sableye.
11. **`CB_KAITO_2` (*The Heavy Latch*)** (`Map 263/265` Ironreach Gallery): Late-night spar with Kaito & Riolu; iron mineshaft gate clangs, Riolu flinches (`+2 Kaito`, bonus Ch13 Tribunal dialogue!).
12. **`NA_GARRET` (*Two Lucarios* — Optional Cameo)** (`Map 265` Lower Pit Shafts, post-`S123`): Optional sister-game cameo battle (`design/CAMEOS.md`).

## Trainers & Data Required (Chapter 9)
- **Past-Cap Dr. Quent (`Lv 57–58` vs. Cap `56`):** `MERIDIAN_QUENT` (`Magnezone 57, Klinklang 57, Electrode 57, Rotom-Heat 57, Reuniclus 58, Porygon-Z 58`).
- **Past-Cap Caldera Multi-Bar Boss (`Lv 58–59` vs. Cap `56`):** Rampaging `Magmortar (58)` & `Coalossal (59)` [2-bar surge].
- **Gym 7 `LEADER_BRANN` (`Cap 56`, `:VOLCANIC`):** `Torkoal (53), Arcanine (54), Camerupt (54), Ceruledge (55), Magmortar (55), Coalossal (56)` → **Anvil Seal (unlocks Cap `60`!)**.
- **Past-Cap Rival `K4` `RIVAL_KESTREL` (`Lv 57–59` vs. Cap `56`):** `Staraptor (57), Weavile (57), Scizor (58), Counter-Starter (58), Zweilous (58), Doublade (59)`.
- **Past-Cap Conclave Tag (`Lv 58–60` vs. Cap `56`):** PC + Kestrel vs. `HOLLOW_SABLE` (`Weavile 58, Toxicroak 59, Drapion 60`) + `HOLLOW_TEO` (`Sharpedo 58, Crawdaunt 58, Golisopod 59`; turns against Sable if `:ebb_teo == :cover || :talk_down`!).
- **Past-Cap Mourner Boss (`Lv 59–60` vs. Cap `56`):** `HOLLOW_MOURNER` (`Shiftry 58, Cacturne 58, Gourgeist 59, Abomasnow 59, Breloom 59, Multi-Bar Trevenant 60`).
- **Rewards:** **Anvil Seal** (Badge 8, unlocks Act III Cap `60`), `TM35 Flamethrower`, `HM FLY` (from Odessa), `OPEN CHAMPION'S CHALK`, optional `MERIDIAN COMM-DEVICE`.
