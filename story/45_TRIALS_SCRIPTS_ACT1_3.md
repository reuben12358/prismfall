# Trial Scripts — Acts I–III Narrative Side-Stories (`45_TRIALS_SCRIPTS_ACT1_3.md`)

> **SUPERSEDED (2026-12-26).** Written for the story before the December reboot. Check each quest against `CANON.md` section 5 (59 old-story Trials cannot be reached on a new save) before citing or wiring it. See `CANON.md` at the repository root.

> **Purpose:** Complete, RPG-box-ready (`<= 145` chars/line, zero inline stage directions, 100% Velmora voice) narrative scripts for six high-impact `:designed` Trials from `design/TRIALS_QUESTS.md` so Claude can wire them straight into `Prismfall Trials` without writing placeholder prose.
> **Rule:** Never alter existing switch/variable IDs or reward specs from `design/TRIALS_QUESTS.md`.

---

## 1. `ZE_ROTOM_RECALL` — *Product Recall* (Act I · Ch5 · Map 183 Lumen Arcade Dept. Store)
- **Prerequisite:** `badges >= 3` · **Giver:** Arcade Floor Manager (Map `183`, Appliance Floor)
- **Reward:** `EXPCANDYM x2`, Rotom Form-Catalog Voucher (permanent free appliance form swaps at Lumen Arcade), `+3` Zenith Trial pts.

### Hook (Floor Manager)
```
[name: Floor Manager] Don't step near the toaster aisle. The toaster just bit an auditor.
[name: Floor Manager] Five display appliances walked off our third-floor showroom before opening bell.
[name: Floor Manager] Meridian's warranty doesn't cover possessed kitchenware. Catch them before noon?
```

### Hide-and-Seek Encounters (5 Appliances Across Map 183 — Each Dashes When You Turn Away!)
1. **Fan Appliance (Linen Section):**
   ```
   [A brass desk-fan rattles violently inside a rack of Gala scarves, blowing receipts into the ceiling!]
   [name: Rotom] Bzz-whirrr!
   [You corner it behind the velvet counter. It blinks sheepish blue sparks and pops back into its crate!]
   [name: System] Returned the Spin-Display Fan! (1/5)
   ```
2. **Mower Appliance (Garden Display):**
   ```
   [A shiny green lawn-trimmer has shaved a suspiciously neat smiley face into the showroom carpet.]
   [name: Clerk] Please tell me that's abstract art.
   [You step on the cord switch. The mower chitters indignantly and clicks onto the recovery cart.]
   [name: System] Returned the Mow-Display Trimmer! (2/5)
   ```
3. **Frost Appliance (Beverage Counter):**
   ```
   [Every bottle of Lemonade on the shelf is frozen into a single glittering glacier block.]
   [name: Shopper] Hey! My soda just winked at me!
   [A sheepish orange spark peeks out from the ice tray before hopping cleanly into your crate.]
   [name: System] Returned the Frost-Display Cooler! (3/5)
   ```
4. **Wash Appliance (Home Goods):**
   ```
   [A soap-foaming washer spins in frantic circles, launching a pair of wardguard socks across the aisle.]
   [name: Rotom] Grrgl-bzzzt!
   [You shut the latch mid-spin. It lets out one dramatic soap bubble and settles down.]
   [name: System] Returned the Wash-Display Drum! (4/5)
   ```
5. **Heat Appliance (Bakery Corner — Mini-Encounter Lv 26 Rotom-Heat or Catchable Tag):**
   ```
   [The runaway convection oven sits proudly atop a pile of warm cinnamon rolls, radiating smug orange static!]
   [name: Floor Manager] That's the ringleader! It toasted three invoices!
   [After calming it in battle or offering a Berry:]
   [name: Rotom] Zzt-zzt!
   [It hops happily onto the manager's clipboard, warming his cold coffee in one polite zap.]
   ```

### Turn-In
```
[name: Floor Manager] Every appliance back, and my coffee's actually hot. You're a miracle worker.
[name: Floor Manager] Take this Showroom Keycard — if you ever partner with a Rotom, our demo floor is yours for free.
```

---

## 2. `ZE_LOWLIGHT_LAMPS` — *Ten Years of Light* (Act II · Ch6 · Map 608 Shattered Lowlight)
- **Prerequisite:** `switch(114)` (Post-Lumen Shatter) · **Giver:** Lowlight Lamp-Tender (Map `608`)
- **Reward:** **Pichu "Spark"** Lv 25 (`LIGHTNINGROD`, knows `Volt Tackle` + `Helping Hand`), `+3` Zenith Trial pts.
- **No-Jokes Zone:** Quiet, tender, reverent aftermath of Ch5's Shatter (`S164` Dex Shrine).

### Hook (Lowlight Lamp-Tender)
```
[name: Lamp-Tender] Ten years I've kept oil in these stairwell lanterns. Nobody left me extra wicks.
[name: Lamp-Tender] Yet every dawn since the Shatter, fresh little glass-bulbs are glowing by the feet of the frozen folk.
[name: Lamp-Tender] Starts down by that boy's shrine on the east landing. Whoever's doing it runs the second boots echo.
```

### Tracking the Warm Bulbs (3 Stops Along Map 608)
- **Stop 1 (West Stairwell Glass Figure):**
  ```
  [A cracked pocket-torch sits neatly upright beside a glassed baker's shoes, humming with faint yellow static.]
  [Tiny scorched paw-prints lead east across the soot.]
  ```
- **Stop 2 (Collapsed Tram Arch):**
  ```
  [Two spare filament bulbs glow softly inside an overturned teacup. A small golden tail vanishes around the pillar.]
  [name: Lamp-Tender] Don't chase it. Whatever it's carrying, it's already afraid of losing one more thing.
  ```
- **Stop 3 (Dex's Shrine — East Landing, Sit Quietly Prompt):**
  ```
  [At the base of Dex's glassed monument sits a ring of six hand-gathered pocket-bulbs — all warm, all humming.]
  [Choice: > Sit quietly beside the shrine. / > Step back for now.]
  ```
  *(If player sits quietly — ZERO battle!)*
  ```
  [You sit down on the cold stone and keep your hands still in your lap.]
  [After a long breath, a soot-streaked PICHU creeps out from behind a brick, dragging one tiny wire bulb bigger than its ear.]
  [It sets the bulb carefully beside Dex's boot, touches both cheeks to the brass base — Pika-chuu! — and lights it gold.]
  [Then it turns, studies the quiet scar beneath your collar, and hops straight into your open palm.]
  [name: Lamp-Tender] ...That's his. Rook's friend's little partner. Guess it decided nobody should walk the dark alone.
  [name: System] Pichu "Spark" joined your team! (It holds a Light Ball sliver and remembers Volt Tackle.)
  ```

---

## 3. `OS_UNOWN_MURALS` — *The Mural Gallery's Missing Letter* (Act II · Ch6 · Map 207 Duneholt Mural Gallery)
- **Prerequisite:** `switch(116)` · **Giver:** Curator-Elect Nasrin Vael (Map `207`)
- **Reward:** `TM28` (Dig / Earth Power slot per `TRIALS_QUESTS.md`), `+3` Ossaria Trial pts, Legend Plate Lore Seed.

### Hook (Curator-Elect Nasrin Vael)
```
[name: Curator Nasrin] Every schoolchild in Ossaria recites the same stone line: "Eighteen fell to bind the sky."
[name: Curator Nasrin] Except the grammar on our oldest frieze doesn't scan. There's a chisel-shaped gap right before the verb.
[name: Curator Nasrin] Find the Unown that fits the stone's missing glyph — let's hear what the desert actually wrote.
```

### Examining the Frieze (Map 207 North Wall)
```
[Carved in pale sandstone: "E I G H T E E N   S H A R D S   S E R V E D   T H E   _   N E   A B O V E — N I N E T E E N   F E L L."]
[The blank socket hums faintly like an Unown-O (or Unown-N per grammar puzzle); bringing the matching Unown lights every rune!]
```

### Resolution (Unown Resonates with the Frieze)
```
[Your Unown drifts out of its Poké Ball and hovers squarely inside the empty chisel-socket. Golden sand shivers loose along the wall!]
[name: Curator Nasrin] ...Wait. Read that last clause again. Not eighteen.
[name: Curator Nasrin] "Nineteen fell. Eighteen were counted; the nineteenth walked."
[name: Curator Nasrin] Warden Sahar's tablets stop at eighteen. Whoever chiselled this out wanted the nineteenth forgotten.
[name: Curator Nasrin] Keep this TM — and keep your eyes open if you ever meet something the Plates won't name.
```

---

## 4. `NA_NOODLE_SCORE` — *A Five Out of Ten* (Act II · Ch7 · Map 220 Mirefen Noodle Cart)
- **Prerequisite:** `badges >= 5` · **Giver:** Mirefen Noodle-Cart Cook (Map `220`)
- **Reward:** **Alolan Grimer** Lv 30 (`POISONTOUCH`), `+2` Nadir Trial pts.
- **Tone:** Pure `15_COMEDY` Nadir breathing-room gem featuring Corvin Mott!

### Hook (Noodle-Cart Cook & Corvin Nearby)
```
[name: Noodle Cook] Three out of ten. Slouched posture, chewed too loud. Next!
[portrait: CORVIN, deadpan] I got a two yesterday and I didn't even speak.
[name: Noodle Cook] You sighed over the broth, Doctor. That's a full-point deduction.
[portrait: CORVIN, neutral] It's the best kelp-bone broth in Nadir and he runs it like an ethics tribunal.
```

### Ordering a Bowl (Player Choice)
```
[name: Noodle Cook] Sit. Eat. Don't ask for extra chili unless you can handle honest criticism.
[Behind the boiling pot, a glossy green-and-yellow ALOLAN GRIMER scrubs a greasy iron ladle until it shines like silver.]
[Choice:]
  > Compliment the broth ("Best soup in Nadir!")
    [name: Noodle Cook] Flattery. Three out of ten. Try again when you've got eyes.
  > Tip double ("Keep the change.")
    [name: Noodle Cook] Bribery. Two out of ten. Same tier as the Doctor.
  > Thank the Alolan Grimer ("Thank you for keeping the pots spotless!")
    [The Alolan Grimer freezes, blinks wide delighted eyes, and lets out a proud bubbly trill!]
    [The Noodle Cook drops his wooden ladle straight onto the counter. His lower lip trembles.]
    [name: Noodle Cook] ...Twelve years on this corner. Not one customer ever thanked Scrubs.
    [name: Noodle Cook] Five. Out. Of. Ten. Highest mark I've ever awarded.
    [portrait: CORVIN, shocked] FIVE?! I saved his nephew's appendix last winter and I'm still stuck at a TWO?!
    [name: Noodle Cook] Your bedside manner is a two, Doctor! Kid, take Scrubs's little cousin — trained on spotless copper!
    [portrait: CORVIN, angry] I am demanding a formal recount!
```

---

## 5. `AS_ASHES` — *Ashes Home* (Act II · Ch8 · Map 650 Scaldwater → Ashmarch Border)
- **Prerequisite:** `badges >= 6` · **Giver:** Legion Quartermaster (Map `650`)
- **Reward:** **Houndour** Lv 34 (`FLASHFIRE`), `+4` Ashkaar Trial pts, Harmony `+1`.
- **Tone:** Grounded human weight of the Ashkaar–Nadir border war; zero melodrama.

### Hook (Legion Quartermaster)
```
[name: Quartermaster] Boy from Nadir signed on at seventeen. Held the caldera ridge through two sulfur squalls.
[name: Quartermaster] His brass urn's packed for Scaldwater, except his Houndour won't let a single soldier touch the handle.
[name: Quartermaster] You're not wearing Legion brass. See if it'll let you walk them both home.
```

### Picking Up the Urn
```
[A scarred HOUNDOUR sits squarely on the wrapped brass bundle, ears flat, embers snapping low between its teeth.]
[When you kneel quietly without reaching for a Poké Ball, it sniffs your sleeve, nudges the strap into your fingers, and falls in beside your left heel.]
```

### Road Choice (Long Ridge vs. Short Canyon)
- **Safe High Ridge:** Quiet walk with two lines of silent companionship as the Houndour keeps pace beside the urn.
- **Short Canyon (Optional Deserter Ambush):**
  ```
  [name: Deserter] Silver-trimmed Legion urn fetches three weeks' rations. Set it down and keep walking.
  [Houndour steps squarely in front of your boots, low growl rumbling like a kiln.]
  [After winning:]
  [name: Deserter] Crazy dog... keep the tin!
  ```

### Delivery at the Scaldwater Door
```
[A small grey-haired woman opens the slat door before you even knock. One look at the brass strap and she doesn't need the letter.]
[name: Mother] ...He always did send the quiet ones to carry his pack.
[She takes the urn with both steady hands, then kneels down to scratch gently behind the Houndour's scarred ear.]
[name: Mother] Good watch, cinder-pup. You brought him all the way to the porch.
[name: Mother] Now go on. Keep marching with someone who's coming back.
[Houndour presses its forehead once against the brass urn, barks once softly, and steps cleanly back to your side.]
[name: System] The loyal Houndour joined your team!
```

---

## 6. `AN_ECHO_HALL` — *The Echo That Answers First* (Act III · Ch13 · Map 346 Lucent Speculum)
- **Prerequisite:** `badges >= 12` · **Giver:** Lector Saffi Ivarne (Map `346`)
- **Reward:** `TM48` (Skill Swap / Psychic Utility slot per `TRIALS_QUESTS.md`), `+4` Antumbra Trial pts, Mindscape & Ilsa Lore.

### Hook (Lector Saffi Ivarne)
```
[name: Lector Saffi] Glass in the Speculum is supposed to repeat what you say two seconds late.
[name: Lector Saffi] Since Tuesday, the north mirror has been answering before anyone opens their mouth.
[name: Lector Saffi] Step up to the pane, listen to the answer first, and figure out what question it's replying to.
```

### Reverse-Dialogue Puzzle (3 Mirror Echoes — Answer Comes First!)
1. **Mirror Answer #1:**
   ```
   [Voice from the cold glass:] "Because she kept her father's earmuffs even after she stopped speaking his name."
   [Pick the matching question:]
   > "Why does Warden Ilsa hate loud rooms?" -> [Glass stays dim. "Close. Ask about what she kept, not what she hates."]
   > "Why won't Ilsa throw away the brass-rimmed earmuffs?" -> [The glass chimes clear lilac! (1/3)]
   > "Where did Valen lose his voice?" -> [Glass frosts over briefly. Try again.]
   ```
2. **Mirror Answer #2:**
   ```
   [Voice from the cold glass:] "Not because he was cruel — because the Crown cracks faster whenever two people love the wearer."
   [Pick the matching question:]
   > "Why did Valen push his own daughter away?" -> [The glass chimes clear lilac! (2/3)]
   > "Why does Voss want the Lattice?" -> [Glass stays dim. "Wrong man. Look closer to the throne."]
   > "Why did Sigrun leave Ashkaar?" -> [Glass stays dim. Try again.]
   ```
3. **Mirror Answer #3:**
   ```
   [Voice from the cold glass:] "Because a mirror only remembers the weight of the hand that held it — never the face that looked in."
   [Pick the matching question:]
   > "Why doesn't the Speculum show my reflection?" -> [The mirror flashes warm silver — and for one heartbeat shows a quiet silhouette holding eighteen stars! (3/3)]
   > "Why is the glass cracked?" -> [Glass stays dim. Try again.]
   ```

### Turn-In
```
[name: Lector Saffi] ...It stopped answering early. Just plain glass again.
[name: Lector Saffi] Whatever was leaning against the other side of the pane... I think it only wanted to know someone was listening.
[name: Lector Saffi] Take this TM. And if you see Warden Ilsa on the Tribunal steps — maybe don't tell her the mirrors talk.
```
