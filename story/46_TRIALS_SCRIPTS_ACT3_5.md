# Trial Scripts — Acts III–V Narrative Side-Stories (`46_TRIALS_SCRIPTS_ACT3_5.md`)

> **SUPERSEDED (2026-12-26).** Written for the story before the December reboot. Check each quest against `CANON.md` section 5 (59 old-story Trials cannot be reached on a new save) before citing or wiring it. See `CANON.md` at the repository root.

> **Purpose:** Complete, RPG-box-ready (`<= 145` chars/line, zero inline stage directions, 100% Velmora voice) narrative scripts for six more `:designed` Trials from `design/TRIALS_QUESTS.md` covering Nadir, Ashkaar, Zenith, and Underveil.

---

## 1. `NA_CLEAN_WATER` — *Clean Water* (Act II · Ch7 · Map 630 Charwell)
- **Prerequisite:** `badges >= 5` · **Giver:** Charwell Char-Burner (Map `630`)
- **Reward:** `$3000`, `+3` Nadir Trial pts, Faction/Harmony standing (`MERIDIAN+1` / `HOLLOW+1` / Harmony canal reroute).

### Hook
```
[name: Char-Burner] Ossarian bone-char cleans three sump canals a week — when the carts actually reach the sluice.
[name: Char-Burner] Someone's been skimming sacks off the night wagon since last Thursday.
[name: Char-Burner] Find who's taking them before the Directorate sends inspectors down here with batons.
```

### Discovery (Lower Canal Arch — Sump Grandmother & Two Coughing Kids)
```
[Behind a rusted lock-wheel, an elderly sump woman packs stolen bone-char into cracked clay water-jugs.]
[name: Sump Grandmother] Go on, shout for the brass coats. See if they care that Lock Four hasn't seen a clean cart since winter.
[name: Sump Grandmother] Meridian routed our water quota uphill to the Spire gardens. My grandkids drink what comes off the brick.
```

### Resolution Choice
- **Option A — Reroute the Canal Locks Yourself (Harmony Puzzle):**
  ```
  [You pull the rusted sluice-wheel two notches east, splitting fresh bone-char runoff straight into Lock Four's basin!]
  [name: Sump Grandmother] ...Look at that. Clear right down to the gravel.
  [name: Char-Burner] Didn't tell a soul — and the ledger still balances. Smartest fix this sump's seen all year.
  ```
- **Option B — Report to Hollow Runners (`HOLLOW+1`):**
  ```
  [name: Hollow Runner] We'll guard Lock Four's barrels by night. Meridian doesn't get to meter clean water.
  ```
- **Option C — Report to Meridian Wardens (`MERIDIAN+1`):**
  ```
  [name: Directorate Clerk] Skimming logged and reclaimed. Standard compliance stipend issued.
  ```

---

## 2. `AS_DRUDDIGON` — *The Lava-Tube Terror* (Act II · Ch8 · Map 664 The Cinderhorn)
- **Prerequisite:** `badges >= 6` · **Giver:** Hearthguild Smith (Map `664`)
- **Reward:** **Druddigon** Lv 37 (`ROUGHSKIN`), `+4` Ashkaar Trial pts (Honesty Law!).

### Hook
```
[name: Hearthguild Smith] Wild Druddigon claimed the east lava-tube three mornings ago.
[name: Hearthguild Smith] Scorched two bellows-tenders and cracked my best tongs in half.
[name: Hearthguild Smith] Beat it cleanly — don't break its spirit — and tell the Herald the truth when you come back down.
```

### Boss Encounter (`:VOLCANIC`, 2-Bar Wild Druddigon Lv 37)
```
[In the orange glow of the basalt tube, a scarred DRUDDIGON flares its crimson crest and slams both claws onto the rock!]
[After winning:]
[Druddigon shakes soot off its snout, studies your team with grudging respect, and nudges your empty Poké Ball forward!]
```

### The Ashkaar Honesty Test (Crucible Herald)
```
[name: Crucible Herald] Well, outlander? Did the Cinderhorn wyrm fold in one blow, or did it make you bleed for the tunnel?
[Choice:]
  > "It fought hard — bruised us good before it yielded." (Honest — Full Reward!)
    [name: Crucible Herald] Ha! Good answer. Ashkaar hates braggarts worse than cowards. Keep the dragon and the coin.
  > "Barely broke a sweat. One hit and it ran crying." (Exaggeration — Honesty Fine!)
    [name: Crucible Herald] Your boots are smoking and your knees are ash-grey, kid. Five-hundred-credit vanity fine!
    [name: Crucible Herald] Druddigon still respects you — don't waste it telling Isenmar tall tales.
```

---

## 3. `NA_PIT_RINGER` — *Pit Ringer* (Act II · Ch9 · Map 263 Ironreach Pit)
- **Prerequisite:** `badges >= 7` · **Giver:** Iron Pit Announcer (Map `263`)
- **Reward:** **Falinks** Lv 38 (`DEFIANT`), `+4` Nadir Trial pts.

### Hook (Comedic Over-the-Top Announcer!)
```
[name: Pit Announcer] LADIES, GENTLEMEN, AND PEOPLE HIDING FROM MERIDIAN TAX COLLECTORS!
[name: Pit Announcer] Six back-to-back bouts! Zero heals! One brass formation waiting at the bottom of the bracket!
[name: Pit Announcer] Step into the chalk circle and let me narrate your questionable life choices!
```

### Final Bout (Boss Falinks + Runt Joins!)
```
[name: Pit Announcer] OH! THE BRASS LINE BREAKS — AND THE TINY REAR TROOPER JUST REFUSED TO STEP BACK!
[After winning, the smallest brass trooper marches straight out of formation and snaps a crisp salute at your boot!]
[name: Pit Announcer] Unbelievable! The runt's defecting to the challenger! Somebody put that on a playbill!
```

---

## 4. `ZE_COURIER` — *Cut Loose* (Act III · Ch12 · Map 730 Anchorhold)
- **Prerequisite:** `badges >= 10` · **Giver:** Anchor-Smithy Pilot (Map `730`)
- **Reward:** **Klefki** Lv 50 (`PRANKSTER`), `+4` Zenith Trial pts, Meridian vs. Smugglers standing.

### Hook
```
[name: Sky-Pilot] Embargo inspectors hit the north mooring in ten minutes. My ignition key-ring's still down at the smithy.
[name: Sky-Pilot] Fair warning — the ring jingles when nobody's holding it. Don't drop it over the cliff edge.
```

### The Reveal & Choice
```
[The brass key-ring floats two inches off the anvil, blinking two wide silver eyes — a mischievous KLEFKI!]
[name: Embargo Inspector] Hold it, traveller! Hand over that vessel's ignition keys under Meridian Harbour Code.
[Choice:]
  > Slip Klefki into your coat pocket ("Never saw any keys, Officer.")
    [Up on the gangway, the pilot grins, cuts the hemp mooring-lines, and lifts smoothly into the gale!]
    [Klefki jingles triumphantly inside your pocket — having no ship left to hold keys for, it claims your badge case!]
  > Hand the keys to the Embargo Inspector (`MERIDIAN+1`)
    [name: Embargo Inspector] Sensible citizen. Meridian appreciates orderly airspace.
    [Klefki slips off the brass ring with an offended chime and latches onto your belt anyway!]
```

---

## 5. `NA_LIFT_STRIKE` — *The Lift Strike* (Act IV · Ch16 · Map 830 Midstair)
- **Prerequisite:** `badges >= 14` · **Giver:** Lift-Workers' Union Steward (Map `830`)
- **Reward:** `$6000`, `+4` Nadir Trial pts, Meridian vs. Hollow standing.

### Hook
```
[name: Union Steward] Three lifts snapped cables last month and Voss docked our hazard pay for "maintenance delays."
[name: Union Steward] Every cage between Zenith and Nadir stays locked until they bolt steel safety brakes on the shafts.
[name: Union Steward] Directorate's marching down Cage Four right now. Climb the rigging and pick which side you're standing on.
```

### Climax on Stalled Cage Four
```
[name: Directorate Officer] Step off the counterweight, kid. Meridian freight moves by sunrise — union or no union.
[If you side with the Union — Battle MERIDIAN_DIRECTORATE:]
[After winning:]
[name: Union Steward] Heard that clang all the way from the Sump! Safety brakes go on first — THEN the lifts roll!
```

---

## 6. `NA_SWEETROT` — *Sweetrot* (Act IV · Ch18 · Map 423 Underveil Moon Market)
- **Prerequisite:** `switch(150)` · **Giver:** Sweetrot Vendor (Map `423`)
- **Reward:** **Poltchageist** Lv 72 (`HOSPITALITY`), `+4` Nadir Trial pts (Running Gag #1: Larch's Kelp Tea!).

### Hook
```
[name: Sweetrot Vendor] Ever since Pecharunt's sugar-fog broke, I can't stand the taste of honey. Makes my teeth ache.
[name: Sweetrot Vendor] I need the foulest, bitterest, most punishing cup of tea on the continent to reset my tongue.
[name: Sweetrot Vendor] Heard some professor down on Elowen Coast brews sea-kelp that strips varnish off oak tables.
```

### Delivery (With Professor Larch's Furious Mail Note!)
```
[Attached to the thermos in sharp red ink: "IT IS MEDICINAL KELP INFUSION, NOT FLOOR STRIPPER. RETURN MY THERMOS. — I. LARCH"]
[The vendor takes one brave sip, shudders down to his boots — and grins ear to ear!]
[name: Sweetrot Vendor] ...Sweet mercy, that tastes like a shipwreck! I can taste salt again!
[From the swirling emerald dregs rises a tiny delighted POLTCHAGEIST, whisking the bitter foam with ecstatic pride!]
[name: Sweetrot Vendor] Keep the little brewer — apparently it thinks Professor Larch's tea is haute cuisine!
```
