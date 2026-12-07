# Script: Chapter 16 — "The Machine & The Sump Raid" (Slag Mesa, Cogsworth, Gym 15 Magnus Strade, Strade Works, Freeing Zekrom & Interlude IV: Wenlow's Protect Stand)

> **Final playable script** for Chapter 16 (**Act IV — The Drowned Crown**, 2026-12-07 Story Reboot).
> **Scope:** **Slag Mesa** (`801`), **Smokestack Parade** (`811`), **Cogsworth** (`400–402`, Canteen, **Clock-Tower** `408`, Sallow's Airship Dock), **Gym 15 — Magnus Strade** (`410–414`, `:FACTORY`), **Strade Works Infiltration** (`403` Foundry Floor, `404` Casting Floor, `405` Drafting Vault, `406` Engine Core Chamber — freeing `Zekrom`), and **Interlude IV: The Sump Raid** (`220` Mirefen Stilt-Walks & `223` Corvin's Infirmary / Quiet Ward).
> **Player Level Cap:** **`83`** (beating Gym 15 Magnus Strade awards the **Gear Seal** and unlocks **Cap `86`**!).
> **Past-Cap Law (Act IV — Standard Story Mode ONLY):** Every major trainer fields **6 Pokémon**. Key story battles exceed your player cap (`83`): **Casting Floor Tag PC + Rook vs. Marchetti + Quent (`Lv 84–85`)**, and **Multi-Bar Boss `Zekrom` (`Lv 85–86`, 3 Bars)**!
> **100% Pokémon-World Soul (CRITICAL):** Strictly Pokémon, Moves, Synchro-Collars, and Plate/Lattice tech throughout! During **Interlude IV (`SUMP-1`)**, Wenlow dies shielding nine-year-old Ama's Quiet Ward stretcher behind his bruised **Chansey's `Protect` barrier** against a **collar-overclocked `Magnezone`'s overloaded `Hyper Beam / Zap Cannon`** — leaving his dented bandage tin (`pf_wenlow_tin` from Ch4 Ebbmouth!) rolling across the wet timber planks!
> **Traveling Crew:** **PC + Rook Calder** (reuniting off-camera in Cogsworth's workers' canteen!).
> **Sources:** `07_ACT_IV.md`, `03_CAST.md`, `09_MYSTERIES_FORESHADOWING.md`, `10_CHOICES_ENDINGS.md` (`:ch16_rook`, `:ch16_zekrom`, `:ch16_magnus` / `:magnus_choice`, `GO_OVERTIME`), `13_CUTSCENES.md` (`ZEK-1`, `SUMP-1`), `15_COMEDY.md` (Ch16 `"Chat Has Opinions"` + Strict No-Jokes Zone from Operation Clear Air through chapter close!), `16_SIDEQUESTS_AND_BONDS.md` (`EL_DOLL_WHO_WAITED`, `ZE_RETURN_TO_SENDER`, `ZE_LAUREATE`, `NA_LIFT_STRIKE`, `CB_MAGNUS_CLOCKTOWER`, `CB_ROOK_TAMSIN_3`).

## Conventions
- **Portrait Cast (Multi-Expression `CAST`):** Rook, Magnus, Marchetti, Quent, Corvin, **Wenlow** (playable in Interlude IV!), Brann (optional forge), plus 1-portrait side cast: Councillor Renata Sallow (`SALLOW`).
- **Plain `[name: X]`:** Cogsworth Workers, Canteen Cook, Voss on Plaza Screen (`[name: Voss (screen)]`), Nadir Commuters, Directorate Officers & Lieutenant, Infirmary Patients, Radio Voices, route/gym trainers.
- **Gym 15 Call:** `Prismfall.gym_battle(pfm_gym(:LEADER_MAGNUS), double: false)` on `:FACTORY`.
- **Casting Floor Tag:** `pbRegisterPartner(:LEADER_ROOK, "Rook", 16)` + `TrainerBattle.start(:MERIDIAN_MARCHETTI, "Helene", 2, :MERIDIAN_QUENT, "Percival", 1)` on `:FACTORY → :SCRAPYARD` (Past-Cap `Lv 84–85`!).
- **Zekrom Call:** `Prismfall::Bosses.wild_battle(:ZEKROM_ENGINE)` (Past-Cap `Lv 85–86`, 3 Bars, `:FACTORY → :SCRAPYARD`).
- **Counter `V137` (`CH16_STEP`):** `0` Slag Mesa · `1` Cogsworth Unity Rally · `2` Canteen Rook Reunion (`:ch16_rook`) · `3` Gym 15 Won (`Gear Seal`, Cap `86`, `Dive`) · `4` Casting Floor Tag Won · `5` Arbiter & Project NULL Blueprints (`S144`) · `6` Zekrom Freed (`ZEK-1`, `S145`) · `7` Magnus Choice (`:ch16_magnus`) · `8` Operation Clear Air (`S146`) · `9` Interlude IV: The Sump Raid (`SUMP-1`) · `10` Dawn Supply-Lift (`V102 = 17`).
- **State Set Here:** `S144 CH16_BLUEPRINTS_GOT`, `S145 CH16_ZEKROM_DONE`, `S146 CH16_PURGE_BEGUN`, `V119 INTERLUDE_ACTIVE` (`4` during Interlude IV → `0` restored). Keys: `:ch16_rook`, `:ch16_zekrom`, `:ch16_magnus` (alias `:magnus_choice`). Game Over: `GO_OVERTIME`. Key Items: `ARBITER BLUEPRINTS`, `pf_wenlow_tin` *(commemorative flag/item callback)*.
- **Strict No-Jokes Zone:** From the **Operation Clear Air** plaza broadcast (`V137 7 → 8`) through all of Interlude IV (`SUMP-1`), Corvin's grief, and the dawn lift down into burning Nadir!

---

# CHAPTER 16 — "The Machine & The Sump Raid"

**Chapter start:** `V102 = 16`, `V137 = 0`.
`CHAPTER CARD: Chapter 16, "The Machine & The Sump Raid".`
**Quest Log ("Eighteen Roads"):** *Cross the Slag Mesa to Cogsworth Foundry (Gym 15). Find what Strade Works is building.*
*(Note: Returning trainers with 14+ Seals can also clear **`EL_DOLL_WHO_WAITED`**, **`ZE_RETURN_TO_SENDER`**, and **`ZE_LAUREATE`** across Elowen and Zenith!)*

---

## Maps 801 & 811 — Slag Mesa (`:WASTELAND`) & Smokestack Parade (`:FACTORY`)
- **Slag Mesa (`801`):** Three hundred years of steaming foundry slag; fused Bleed-glass field (**Slagglass**) holding **Glassfall Sliver #1** and static **Heatmor "Torch"** (`Lv 78`, Flash Fire) dining politely beside a Durant mound. 4 trainers (`Lv 78–79`: Scrap-picker Doyle, Punk Vex, Biker Ratchet, Surveyor Hale).
  - `[name: Scrap-Picker] Day shift's Zenith. Night shift's Nadir. Third shift's whoever won't collapse.`
- **Smokestack Parade (`811`):** Chimney gantries hung with Directorate sunbursts; climbing the highest stack yields **Glassfall Sliver #2** and static **Galarian Weezing "Clear Air"** (`Lv 78`, Neutralizing Gas — *"Just breathes soot in and clean air out. Best thing in Cogsworth."*). 3 trainers (`Lv 79–80`: Stoker Maeve, Dr. Ilkley, Officer Penrose).

---

## Maps 400–402, 408 — Cogsworth: **The Unity Rally** (`V137 == 0 → 1`)
```
(Three-shift iron foundries roaring day and night; clock-towers chiming the quarter together. Under a colossal plaza screen fills a silent crowd beneath Aurelian Voss's serene face.)
[name: Voss (screen)] Order. Light. Unity.
[name: Voss (screen)] For three centuries the Bleed has devoured Velmora's children.
[name: Voss (screen)] Strade Works builds the machine that ends it forever.
[name: Voss (screen)] Every rivet set tonight is a child who never turns to glass.
[name: Worker] Don't know what we're forging. Round, massive. Eighteen locks.
V137 = 1.
```
- **Cogsworth Facilities & Sidequests (`400–402, 408`):**
  - Center (`401`), Mart (`402`: Badge-15 stock, Metal Coat, Synthetic Seeds), 2 trainers (`Lv 80`: Ace Trainer Delphine, Gentleman Cardew).
  - **Bathysphere Works (`400` canal):** Unlocks **Dive** suits after Gym 15 (**Glassfall Sliver #4** on canal floor).
  - **Clock-Tower (`408`):** Climb the giant gears for **Glassfall Sliver #3** — becomes **`CB_MAGNUS_CLOCKTOWER`** hangout after `:conscience`!
  - **`NA_LIFT_STRIKE`:** Midstair lift-union strike quest (**closes permanently once `S146` Operation Clear Air starts!**).
  - **`ZE_LETTERS_DOWN`:** Collect five third-shift Nadir commuters' letters for home before `S146` (delivered in Ch17 Underveil, including `"Mum, Underveil, the green door"`!).

---

## Cogsworth Workers' Canteen: **Rook Incognito** (`V137 == 1 → 2`)
*(Comedy Scene Ch16 `"Chat Has Opinions"` from `15_COMEDY.md` §4 — strictly BEFORE Strade Works & Sump Raid!)*
```
(Steam, clattering soup bowls, off-shift foundry hands. Hunched in a grey work-coat at the back table without his Rotom drone sits unshaven Rook Calder — whispering intently to a potted fern!)
[portrait: ROOK, smug] Chat, do we look undercover? Rate the hoodie one to ten.
[portrait: ROOK, panic] [emote: sweat] Wait — there's no drone. I'm talking to a fern.
> Ten out of ten.
[portrait: ROOK, happy] Thanks, fern! ...Wait, that was you. Don't tell Tamsin I talked to a fern!
```
- **Sidequest Hook — `CB_ROOK_TAMSIN_3` *(Rook ↔ Tamsin Slow-Burn Romance!)*:** Between soup bites, Rook anxiously shows you a half-typed off-camera Rotom-text to Tamsin (*"Does silk thread wash out foundry soot? Asking for a coat. Not filming this."*) and asks your advice on sending it — deepening the Rook ↔ Tamsin romance flag ahead of Ch20's Ribbon scene!
- **Gift EventMon:** Nadir mechanic at the next table gifts **Varoom "Lugnut"** (`Lv 48`, Overcoat — *"Outgrew my lunch-tin. You look like you've got a bigger one."*).

### Rook's Spire Footage (`CHOICE :ch16_rook`)
```
(Rook pushes his empty bowl aside, lowering his voice beneath the canteen din.)
[portrait: ROOK, sad] I've gone back to Lowlight Alley every night. To see Dex and his Yamper.
[name: Rook] Nobody films that. And with Calla Wren's help, I pulled Spire's vault backups.
(He slides a small Lattice slate across the table. Grainy security footage plays: a woman in a long coat swiping a live Meridian keycard at the Zap Plate Vault on Lowlight night — turning clearly into SABLE!)
[portrait: ROOK, neutral] Sable. Meridian keycard. Night of the Shatter.
[name: Rook] I've held this for months. Tell me what to do, \PN.
[name: Rook] Leak it across every screen tonight — or hold it for Crownhaven's opening night?
```
```
> Leak the Spire footage right now. (leak_now)
  Script: pf_choose(:ch16_rook, :leak_now)
  [portrait: ROOK, neutral] Okay. No Rotom. Every Zenith feed at once.
  (Across Cogsworth's plaza screens, Sable's vault footage cuts straight over Voss's Unity Rally! Rook's slate vibrates forty times nonstop.)
  [portrait: ROOK, shocked] Meridian legal. Legal again. Oh — my contract's terminated by text.
  [portrait: ROOK, happy] Blacklisted from Spire! ...Wait. Is this what being free feels like?
  [name: Rook] Good news: Meridian forgot to cancel my Strade Works contractor card. Let's move.
> Hold it for the Festival opening ceremony. (hold)
  Script: pf_choose(:ch16_rook, :hold)   # sets ROOK_CUTS_GRID!
  [portrait: ROOK, happy] Forty thousand people and Voss onstage. Worst possible moment.
  [name: Rook] I'm good at moments. And I keep my Spire clearance AND my Strade keycards.
  [portrait: ROOK, neutral] Want to see what Strade Works is really building tonight?
V137 = 2.
```

---

## Gym 15 — Strade Works Foundry (`410–414`, `:FACTORY` · Cap `83`)
- `410` Gatehouse (tick-clock teach) · `411` Assembly Line (shared conveyor belts) · `412` Crane Bay (crate press) · `413` Arena · `414` Tolerance Lab (optional Mastery).
- **Gym 15 Trainers (6, Lv 79–82):** Engineer ×2, Worker ×2, Scientist, Meridian Foreman.

### Map 413 — Warden Magnus Strade (`Steel`, Single Battle, Full 6-Mon · Cap `83`)
```
(A spotless white steel arena suspended above roaring crucibles. Magnus Strade checks a silver pocket watch with his self-engineered prosthetic left hand.)
[portrait: MAGNUS, neutral] Four minutes twelve through the Crane Bay. Acceptable tolerance.
[name: Magnus] Faith gave Velmora three centuries of Bleed. Engineering ends it cleanly.
[name: Magnus] Begin when ready. I am always ready — it saves time.
BATTLE: Prismfall.gym_battle(pfm_gym(:LEADER_MAGNUS), double: false)
# LOCKED Full 6-Mon Precision Team (Cap 83):
# Klinklang (80) · Excadrill (81) · Kingambit (81) · Corviknight (82) · Magnezone (82)
# Ace: Mega Metagross "Engine" (83 — four linked brains out-calculating a supercomputer!) on :FACTORY.
```
- **Mid-battle (Metagross Mega Evolves):** `[bubble: MAGNUS, neutral, sparkle] Foundry plating locked. Tolerances: zero.`
```
(WIN:)
[portrait: MAGNUS, neutral] Within tolerance. Yours, not mine.
RECEIVE: GEAR SEAL (Badge 15 — Unlocks Player Level Cap 86!) & TM91 FLASH CANNON.
[name: Magnus] Visit the bathysphere works for a Dive suit. Canals here run deeper than maps show.
RECEIVE: DIVE SUIT (at Bathysphere Works).
V137 = 3.
```
*(Optional Forge Thread from 15 Seals onward: visiting **Brann Holloway** at Cindervault Hearthguild Hall `244` triggers **`AS_FORGE_REMEMBERS`** and awards **`CAMERUPTITE`**!)*

---

## Maps 403–406 — Strade Works Night Infiltration (`PC + Rook` Tag Team!)
- **Foundry Floor (`403`):** Rook swipes his contractor lanyard at the side gate (*"Rule one: when the whistle blows, we run. No heroics!"*). Stealth-lite night-shift floor with 3 patrolling foremen (`Lv 81–82`: Briggs, Oyelaran, Engineer Pask).

### Map 404 — Casting Floor: **Tag Battle `PC + Rook` vs. `Marchetti + Quent`** *(Past-Cap `Lv 84–85`!)* (`V137 == 3 → 4`)
```
(Cathedral-sized hall of glowing molten channels and suspended iron ladles. Waiting on the center gantry stand Commander Helene Marchetti and beaming Dr. Percival Quent!)
[if MARCHETTI_TURNED]
  [portrait: MARCHETTI, neutral] I'm here because he is. Don't read into it. ...Actually, do.
[else]
  [portrait: MARCHETTI, neutral] Spire logged your contractor card forty minutes ago, Calder.
[portrait: QUENT, happy] And our favorite anomaly! Still skipping your medical, I see!
[portrait: ROOK, angry] Hey, Doctor? Chat says you're deeply creepy. Chat's right for once!
WARNING: PAST-CAP ADMIN TAG! Marchetti & Quent field Lv 84–85 Pokémon (Player Cap: 83)!
Script: pbRegisterPartner(:LEADER_ROOK, "Rook", 16)   # Kilowattrel 82, Toxtricity 82, Rotom-Wash 83
BATTLE: TrainerBattle.start(:MERIDIAN_MARCHETTI, "Helene", 2, :MERIDIAN_QUENT, "Percival", 1)
# Marchetti (Bastiodon 84, Corviknight 84, Mega Houndoom 85) + Quent (Bronzong 84, Magnezone 84, Porygon-Z 85)
# Field: :FACTORY (shifts to :SCRAPYARD on Bronzong Explosion or heavy Ground shockwaves!).
(WIN:)
[if MARCHETTI_TURNED]
  [portrait: MARCHETTI, neutral] Troopers! They broke for the east stair — sweep east!
  (Her officers thunder east. You and Rook slip quietly up the unguarded west stair.)
[else]
  [portrait: MARCHETTI, angry] Pull the doctor back! The gantry's buckling!
[portrait: QUENT, neutral] Simply dazzling readings! Do drop by Crownhaven soon!
V137 = 4.
```

### Map 405 — Drafting Vault: **Arbiter Engine & Project NULL Blueprints** (`V137 == 4 → 5`, `S144`)
```
(Drafting lamps over a ship-length table pinned with colossal blue-ink schematics — and **Glassfall Sliver #5** crumpled in the waste-bin beside a whirring copier!)
(Sheet One: CROWNHAVEN FESTIVAL ARENA RENOVATION — ARBITER ENGINE. Eighteen Plate locks built directly beneath the arena stone around a golden hand-shaped cradle: "Keystone — recover from site AURELIA.")
(At the sheet's lower margin, boxed in neat black ink:)
(CALIBRATION SUBJECT: UNIMPRINTED-01. RETENTION: INDEFINITE.)
(Sheet Two: PROJECT NULL — SYNTHETIC RKS PROTOTYPE. Anatomical blueprint of a chimera beast wearing a heavy iron control mask engineered to imitate Arceus's Multitype!)
[portrait: ROOK, shocked] "Unimprinted-01"... that's YOU! What the blazes is "indefinite retention"?!
[name: Rook] And what did Quent build in that second folder?! A fake god?!
(Rook feeds both blueprint rolls through the copier and jams the stack into your pack.)
RECEIVE: ARBITER BLUEPRINTS (Key Item). Switch S144 CH16_BLUEPRINTS_GOT = ON. V137 = 5.
```

### Map 406 — Engine Core Chamber: **Freeing `Zekrom` (`ZEK-1`)** *(Past-Cap `Lv 85–86`!)* (`V137 == 5 → 6`, `S145`)
```
(A three-storey iron dynamo! Inside a cage of golden Lattice bars sits a cracked house-sized Dark Stone — and chained within a hundred humming power cables strains colossal black ZEKROM, tail-turbine screaming cyan lightning!)
[portrait: ROOK, shocked] That's what's been lighting Zenith's grid... a chained dragon!
(Zekrom locks blazing red eyes onto your chest shard. It doesn't want a fight — it wants you to snap the golden chains!)
WARNING: PAST-CAP LEGENDARY BOSS! Zekrom is Lv 85–86 (3 Bars vs. Player Cap 83)!
BOSS BATTLE (Multi-Bar — 3 Bars): Prismfall::Bosses.wild_battle(:ZEKROM_ENGINE)
# Lv 85–86 · :FACTORY → :SCRAPYARD on Bar 2 as containment pylons shatter!
[CUTSCENE ZEK-1: "Zekrom Breakout" — All four Lattice chains snap sequentially; Zekrom unfolds massive black wings, meets your eyes for one electric heartbeat, and rockets straight through Strade Works' glass skylight into Zenith's thunderheads!]
[portrait: ROOK, shocked] ...Well. There goes Voss's battery.
Script: pf_choose(:ch16_zekrom, :freed)
Switch S145 CH16_ZEKROM_DONE = ON. V137 = 6.
```
- **Game Over `GO_OVERTIME` ("Overtime"):** Red containment klaxon screams (`VENT IN THREE... TWO... ONE`). Rook warns you twice to abandon the copier's remaining annex pages (`"No heroics! I'm not saying it a third time!"`). Staying past `ONE` triggers `Prismfall.game_over(:GO_OVERTIME)` *(Epitaph: "You stayed past the whistle. Strade Works issued a statement about an industrial accident.")*. Leaving dives cleanly through the sealing bulkhead!

---

## Ruined Drafting Vault (`405`): **Magnus Strade's Reckoning** (`V137 == 6 → 7`)
```
(Rain pours through the shattered ceiling onto soaked blueprints. Alone amid the ruin, Magnus smooths one wet schematic gently with his steel hand.)
[portrait: MAGNUS, neutral] Don't run. I didn't call security. I won't.
[name: Magnus] I build tolerances, not traps. Voss told me it was a Plate stabilizer.
[portrait: MAGNUS, sad] I learned the truth two years ago — that box at the bottom.
[name: Magnus] I kept building because the math was clean and the alternative was the Bleed.
[portrait: MAGNUS, neutral] I didn't know "Unimprinted-01" was a child until you ran my Crane Bay.
(Click, click, click — he winds his pocket watch.)
[name: Magnus] What will you do with me?
```
**MAJOR CHOICE `:ch16_magnus`** *(Alias `:magnus_choice`)*
```
> Expose Magnus publicly to Councillor Renata Sallow and the Accord. (expose)
  Script: pf_choose(:ch16_magnus, :expose)   # sets MAGNUS_EXPOSED!
  (Before dawn at Sallow's airship dock, Councillor Sallow reads the wet schematics by gas-lamp.)
  [portrait: SALLOW, neutral] Oh, Aurelian — you fool. He loses his board vote at nine sharp.
  (At sunrise, Directorate officers arrest Magnus beneath Voss's plaza screen. He doesn't resist.)
  [portrait: MAGNUS, neutral] Correct. Unpleasant. Correct.
  (Unlocks Sallow's Airship Dock hangout!)
> Appeal to his engineering ethics privately — hold up your designation sheet. (conscience)
  Script: pf_choose(:ch16_magnus, :conscience)   # sets MAGNUS_KEPT_FAITH (pulls Engine governor in Ch21!)
  (You say nothing — just hold up CALIBRATION SUBJECT: UNIMPRINTED-01 in the falling rain.)
  [portrait: MAGNUS, sad] ...Will I let a machine I built kill a child.
  (Click, click, click. He pockets his watch and quietly begins gathering soaked sheets alone.)
  (Unlocks sidequest hangout CB_MAGNUS_CLOCKTOWER on Map 408 — winding Cogsworth's clocks by hand!)
V137 = 7.
```

---

## Cogsworth Plaza: **Operation Clear Air** *(STRICT NO-JOKES ZONE BEGINS! `V137 == 7 → 8`, `S146`)*
```
(Past midnight. Third-shift whistles die mid-note. On every giant screen in Cogsworth burns a white sunburst over black steel: OPERATION CLEAR AIR.)
[name: Voss (screen)] Since the Fault drained the Sump, Nadir has descended into lawlessness.
[name: Voss (screen)] Tonight, Meridian's Directorate restores order to Underveil and Mirefen.
[name: Voss (screen)] Topside, sleep safely. By morning, the air will be clear.
(On screen, synchronized columns of Synchro-Collared Bastiodon, Houndoom, and Magnezone units march into Zenith's freight lifts descending into the dark!)
[name: Worker] ...My mum lives down there.
Switch S146 CH16_PURGE_BEGUN = ON. V137 = 8.
(NA_LIFT_STRIKE and ZE_LETTERS_DOWN collection close permanently here.)
```

---

# INTERLUDE IV — "The Sump Raid" *(Playable as Wenlow! `V137 == 8 → 9` — 100% POKÉMON-NATIVE!)*
*(STRICT NO-JOKES ZONE! Fade to black → Title Card: `INTERLUDE IV — The Sump Raid`. `V119 = 4`: playable charset **Wenlow**, wearing Corvin's too-big apron with his dented bandage tin (`pf_wenlow_tin` from Ch4 Ebbmouth!) tucked in the pocket. Party: Wenlow's bruised **`Chansey` (`Lv 80`, Protect / Soft-Boiled)** + Corvin's spare ward team **`Amoonguss` (`80`), `Swalot` (`80`), `Gastrodon` (`80`)**.)*

## Map 223 — Mirefen Infirmary & Quiet Ward (Night Rain)
```
(Rain drums on tin eaves. Behind the glass-bead curtain sleep forty dreaming Fixed patients — Gran Halley with her warm Growlithe, the miner's faithful Sableye, and nine-year-old Ama with her salt-crystal hair.)
(Wenlow balances three hot broth trays past the cots with a warm, tired grin.)
[portrait: WENLOW, happy] Evening rounds! Mrs. Pell, fresh water. Old Fisk, the green bottle!
[if CORVIN_FREED]
  [portrait: WENLOW, neutral] Infirmary to Cragholm! Doctor, I'm back with the salve crates!
  [name: Wenlow] Turned every pillow. Even the glass ones are fine. You never laugh at that one.
[else]
  [portrait: WENLOW, neutral] Back from the seams, Doctor. Somebody had to turn the glass ones.
(The shelf radio spits frantic static — a Mirefen fisher shouting over sirens!)
[name: Radio] Infirmary! Grey coats on the east stilt-walks — collared Houndoom and Magnezone!
[name: Radio] Sweeping every house! They've got a Sweetrot list!
(For the first time since Ebbmouth's docks, Wenlow sets down all three trays cleanly without spilling a single drop. His Chansey presses firmly against his knee.)
[portrait: WENLOW, neutral] ...Okay. Okay. I've read the book twice. Come on, Chansey.
```

### Interlude Play (`223` & `220` Stilt-Walks — Three Tasks in Any Order)
1. **Evacuate the six walking patients** down the back ladder to marsh skiffs (*"Is it the gangs?" / "No, Mrs. Pell. It's Meridian." / "Oh, that's worse."*).
2. **Hide four shaking Sweetrot patients** under linen sheets among the forty crystallized sleepers in the Quiet Ward:
   ```
   [portrait: WENLOW, neutral] Hold still under the sheet. Nobody ever looks at the glass ones.
   ```
3. **Hold the stilt-walks** against two Directorate Officers (`:CORROSIVE_MIRE`, `Lv 80–81` collared units):
   ```
   BATTLE: TrainerBattle.start(:MERIDIAN_DIRECTORATE, "Grane")   # Mightyena 80, Houndoom 80, Magnezone 81
   BATTLE: TrainerBattle.start(:MERIDIAN_DIRECTORATE, "Tull")    # Arcanine 80, Corviknight 80, Bastiodon 81
   [name: Officer Tull] Medic, step aside — there's a list!
   [portrait: WENLOW, neutral] I'm not important enough for lists. Go back topside!
   ```

## The Quiet Ward Doorway (`223`) — **Wenlow's Protect Stand (`SUMP-1`)** *(UNPREVENTABLE — 100% POKÉMON-NATIVE!)*
```
(BGM cuts dead. Only night rain on the tin roof.)
(The Infirmary doors burst inward! Meridian's iron BASTIODON shield-line locks across the threshold, flanked by snarling collared HOUNDOOM and humming MAGNEZONE strike units — red Synchro-Collar lights pulsing wildly in lockstep!)
[name: Directorate Officer] Operation Clear Air! Sweep every ward!
(Inside the doorway, Wenlow wheels nine-year-old crystallized AMA's rolling stretcher toward the rear skiff lane. Suddenly a lead MAGNEZONE's overloaded Synchro-Collar sparks blinding crimson — breaking formation as its single eye locks a roaring HYPER BEAM / ZAP CANNON charge straight onto Ama's stretcher!)
[portrait: WENLOW, panic] Wait — STOP! That's a child! This is a HOSPITAL—!
[CUTSCENE SUMP-1: "Wenlow's Protect Stand" — Wenlow hurls himself and his bruised CHANSEY squarely in front of Ama's stretcher! Chansey plants its feet and throws up a shimmering emerald hex-barrier of PROTECT!]
[portrait: WENLOW, angry] Hold it, Chansey! Just hold it one second—!
(The collar-overclocked HYPER BEAM / ZAP CANNON slams straight into the green Protect dome! Hairline white fractures spiderweb across the barrier —)
[anim: INSTANT FULL-SCREEN SILENT WHITE-OUT — ALL AUDIO CUTS DEAD FOR 2.5 SECONDS!]
(Slow fade-in onto wet timber planks veiled in drifting ash. Zero music. Only three sounds:)
(1. The fading electrical crackle of a burnt-out Synchro-Collar snapping open on the floor.)
(2. Wenlow's dented bandage tin — pf_wenlow_tin, from Ebbmouth's docks — clattering gently to a stop beside the unharmed stretcher.)
(3. Behind the desk, Wenlow's neat, unbroken tea tray resting completely untouched.)
Script: V119 = 0   # Restore PC party & charset during the fade.
```

### Grief Aftermath (`V137 == 9`)
```
[if CORVIN_FREED]
  (Cragholm Deep Seams field hospital. Corvin Mott sits frozen beside a static-filled radio, plague mask clenched tight in shaking gloved hands.)
  [name: Radio] ...Infirmary to Cragholm... Doctor... the boy. The boy held the door...
  (Pip steps toward the doorway; old Bastian lays one gentle hand on her shoulder and stops her.)
[else]
  (A grey Directorate holding cell. Corvin sits unmasked, bandaged knuckles on his knees. A careless guard chews outside the bars.)
  [name: Guard] Cleared Mirefen last night. Your little clinic. Some medic kid wouldn't move.
  (Corvin rises slowly and walks right up to the bars without a word. The guard stops chewing.)
```
*(Because Wenlow held the doorway, all forty dreaming patients — including Ama — and all four hidden Sweetrot patients survive untouched. `"Nobody ever looks at the glass ones"` holds true.)*

---

## Cogsworth Supply-Lift at Dawn (`400`): **Descending Into Smoke** (`V137 == 9 → 10`)
```
(Grey dawn over silent smokestacks. Rook stands holding open the iron supply-lift gate, work-coat buttoned high, red-eyed. On the nearby Center Circular flicker two short messages — Tamsin: "Not Wenlow. Tell me it wasn't Wenlow." Juno: "We're coming down.")
[portrait: ROOK, sad] Heard it on the union band. Mirefen Infirmary.
[name: Rook] Corvin's kid. He jumped in front of a collared beam for a stretcher.
(Rook cannot say another word. He pulls the lift lever.)
(The iron cage drops through the floor of Zenith. Far below, Nadir's tiered lanterns vanish under straight pillars of grey morning smoke rising from Underveil.)
(Heavy in your Bag sit the Arbiter Blueprints: CALIBRATION SUBJECT: UNIMPRINTED-01.)
V137 = 10. Variable V102 STORY_CHAPTER = 17.
QUEST LOG: "Eighteen Roads" — Descend into Underveil. Nadir is burning. Gym 16 awaits.
```

---

## Event, Sidequest & Roster Checklist (Chapter 16)
- **All 6 Sidequests (`16_SIDEQUESTS_AND_BONDS.md`) Hooked:** `EL_DOLL_WHO_WAITED` (14+ Seals), `ZE_RETURN_TO_SENDER` (14+ Seals), `ZE_LAUREATE` (Zenith), `NA_LIFT_STRIKE` (Midstair, closes at `S146`), `CB_MAGNUS_CLOCKTOWER` (`Map 408`, post-`:conscience`), `CB_ROOK_TAMSIN_3` (Canteen) + `ZE_LETTERS_DOWN` & `AS_FORGE_REMEMBERS` (15+ Seals, `Cameruptite`).
- **Regular Trainers (18, Lv 78–82, Standard Mode):** `801` (4), `811` (3), `400` (2), Gym 15 (6), `403` (3).
- **Major / Boss Fights (Standard Story Mode, Full 6-Mon / Past-Cap):** Gym 15 Magnus (`80–83`, Cap `83`, Ace Mega Metagross), Casting Floor Tag PC + Rook vs. Marchetti + Quent (`84–85`), Zekrom (`85–86`, 3 Bars, `:FACTORY → :SCRAPYARD`), Interlude IV Wenlow vs. Officers Grane & Tull (`80–81`).
