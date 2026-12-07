# Script: Chapter 21 — "The Shattered Crown & The 18-Plate Chord" (Coronation Hijack, Voss Lv 100 & Silvally, Valen's Sacrifice, 18-Plate Arceus & Main Endings → Unlocks Cap 100!)

> **Final playable script** for Chapter 21 (**Act V — Sovereign Finale**, 2026-12-07 Story Reboot).
> **Maps:** The Meridian Prism Arena (floor, Concordance Ring, stands, machine-gallery, broadcast gantry, Meridian box) and the Crownhaven caldera, followed by Ending Vignettes across Velmora (Lowlight Alley, Verdance Bride Tree, Mirefen Quiet Ward, Marrowgate, Glassfall Scar, Basilica Roof, Ferrow's Landing rail).
> **Level Cap & Champion Unlock Law (LOCKED):** You fight **Voss (`Lv 100`, Ace `Silvally "Project NULL"`)** and **18-Plate Bound Arceus** while still at Festival **Cap `95`**! Clearing Chapter 21 crowns you Champion and **UNLOCKS PLAYER LEVEL CAP `100`** for the entire Post-Game!
> **100% Pokémon-World Soul:** Strictly Pokémon-native combat throughout the hijack, allies montage, and climax — every intervention runs through Pokémon, Moves, Fields, Plates, and Lattice relays!
> **Order:** Follows `story/39_SCRIPT_CH20.md` (immediately after defeating Grand Final Sovereign Valen `Lv 100`!). `story/41_SCRIPT_POSTGAME.md` (*Cap 100 Post-Game*) follows.
> **Sources:** `08_ACT_V.md`, `10_CHOICES_ENDINGS.md` §5, **`11_FINALE_LINES.md`** (all 36 release/refusal lines in Reboot Gym 1–18 order!), `13_CUTSCENES.md` (`ARC-1`), `15_COMEDY.md` (STRICT NO-JOKES ZONE until Homecoming Epilogue `"Lecture Forty"`!).

## Conventions
- **STRICT NO-JOKES ZONE:** Zero jokes, emote pops, or comic gags from the Coronation (`V142 = 0`) all the way through Arceus's departure! Only **Homecoming Epilogue `"Lecture Forty"`** (`15_COMEDY.md` §4) restores warmth after the credits/montage.
- **Festival Manager:**
  - Hijack Boss: `Prismfall::Festival.next_match` (Stage `:HIJACK`, Voss `Lv 100` or Quent if `VOSS_DISCREDITED`).
  - True Finale: `Prismfall::Festival.next_match` (Stage `:ARCEUS`, `:ARCEUS_FINALE`, 6 Bars × 3 Locks in exact **Reboot Gym 1–18 Order**!).
- **Counter `V142` (`CH21_STEP`):** `0` Coronation (`:ch21_crown`) · `1` Hijack (`ARC-1`, `:ch21_hand`) · `2` 11-Lamp Allies Montage · `3` Tag Battle (PC + Kestrel/Juno vs. Quent & Kroll) · `4` Voss `Lv 100` Boss (`:ch21_reach_kestrel`) · `5` Arceus Descends (`:ch21_spare_voss`) · `6` Valen Holds the Ring · `7` 18-Plate Arceus Won (`S159`) · `8` Valen's Passing · `9` Arceus Speaks (`:ch21_final`, `:ch21_boon`) · `10` Ending Runs & **Cap `100` Unlocked (`S160`)**!
- **State Set Here:** `S159 CH21_FINALE_DONE`, `S160 POSTGAME` (all endings except *The Gilded Chain*), `PC_SPARED_VOSS`, Champion Level Cap **`100`** unlocked! Keys: `:ch21_crown`, `:ch21_hand`, `:ch21_reach_kestrel`, `:ch21_spare_voss`, `:ch21_final`, `:ch21_boon`. Game Over: `GO_HIS_HAND`.

---

# CHAPTER 21 — "The Shattered Crown & The 18-Plate Chord"

**Chapter start:** `V102 = 21`, `V142 = 0`. *(Picks up directly from Valen's Grand Final defeat on Day 7!)*

---

## 1. The Coronation (`V142 == 0 → 1`)
```
(The Prism Choir rises in white. Forty thousand citizens stand hushed as Sovereign Valen lifts the cracked Crown from his brow — thin golden light spilling through the fissure — and steps inside the Concordance Ring to face you.)
[portrait: VALEN, neutral] (quietly, only for you) I'm sorry. Hold still.
> Kneel. (kneel)
  Script: pf_choose(:ch21_crown, :kneel)
> Stand tall. (stand)
  Script: pf_choose(:ch21_crown, :stand)
> Step back. (step_back)
  Script: pf_choose(:ch21_crown, :step_back)
(Valen lifts the Crown over your head.)
(All eighteen Plates in the Ring SCREAM at once!)
V142 = 1.
```

---

## 2. The Hijack (`ARC-1` Shot 1, `V142 == 1 → 2` — Key Event 1)
```
[anim: all 18 stadium rings flare blinding gold inward; the central flagstones split open!]
(From beneath the Prism Arena rises the colossal golden Keystone Cradle from Drowned Aurelia — open palm facing the sky. Eighteen golden Lattice chains erupt from the Plate pylons, sealing every exit in the stadium!)
(The cracked Crown rips from Valen's hand into the cradle's palm; your chest shard drags you onto one knee beside it!)
(Descending calmly from the Meridian box in a humming brass-and-Lattice harness comes Aurelian Voss.)
[if !VOSS_DISCREDITED]
  [portrait: VOSS, neutral] You carried my key through eighteen doors.
  [name: Voss] Let me show you what it opens.
[else]
  (Not Voss — Dr. Percival Quent, giggling in Voss's harness while Voss stands pale in the gallery!)
  [portrait: QUENT, happy] Oh, the readings! He never let me drive!

(Voss extends one open hand — calm, almost gentle — beside the glowing golden cradle.)
[portrait: VOSS, neutral] Stand up. Stand with me. It doesn't have to hurt.
[if VOSS_ACCEPTED]
  > Take Voss's hand. (take)
    Script: pf_choose(:ch21_hand, :take)
    (The Arbiter Engine's glare softens to steady amber. Arceus is never fought.)
    → Trigger Ending: Prismfall.trigger_ending(:END_CONCORD_DAWN)
  > Refuse his hand. (refuse)
    Script: pf_choose(:ch21_hand, :refuse)
    [portrait: VOSS, sad] [emote: dots] ...You promised.
[else]
  > Take his hand.
    Script: Prismfall.game_over(:GO_HIS_HAND)
    # Epitaph: "It didn't hurt. That was the cruelest part."
  > Refuse.
V142 = 2.
```

---

## 3. The 11-Lamp Allies Montage (`ARC-1` Shot 2, `V142 == 2 → 3`)
*(100% Pokémon-Native! Rapid 1.5s cuts across Velmora as Professor Larch's 11-lamp console flashes each Engine crack you earned across 200 hours!)*
- **`ROOK_CUTS_GRID` *(Lamp)*:** Rook throws Lumen Spire's main breaker beside his Rotom: *"First time Lumen's been dark in ten years. Kinda pretty."* The Engine flickers hard!
- **Tamsin *(Always)*:** Tamsin's **Galvantula** weave luminous silk-nets overhead, catching shattering crystal beams above the bleachers!
- **`NYX_PRECISE` *(Lamp)*:** Nyx taps one relay switch with **Umbreon & Weavile** — severing Meridian's stadium grid cleanly! *(Else: Nyx's **Umbreon, Weavile & Zoroark** tear straight through the relay guard squad — costly, exhausting, zero lamp.)*
- **`MAGNUS_KEPT_FAITH` *(Lamp)*:** Magnus wrenches the Arbiter Engine's safety governor free inside the sub-gallery: *"No machine I built will kill a child. Go!"*
- **`MARCHETTI_TURNED` *(Lamp)*:** Commander Marchetti keys the Directorate channel: *"All squads, stand down! Not for this. Never for this!"*
- **`TELEMETRY_SABOTAGED` *(Lamp)*:** Larch shouts over radio: *"It's miscalibrated! Reaching for a resonance a quarter-tone off!"*
- **Calla's Schematics (`:ch20_calla`):** One lamp (`:shelter`), or two (`:send_back` — Larch touches the second lamp in quiet grief).
- **The Sky & Caldera *(Always + War Outcomes)*:** **Sigrun & Reshiram** scatter Meridian's airships — joined by **Dominar Hrothgar's dragon-wings** (`DOMINAR_SWAYED`) AND **Isenmar's glacier-riders** (`WAR_STOPPED`) flying side by side! **Marisol's** boats and **Edda** evacuate Lower Crownhaven while **Odessa's Corviknight** pull citizens off upper tiers!
- **The Pylons & Gate:** **Lantern Hollow** (`LANTERN_HOLDS`, led by Rowan / Teo / Thistle & Wick) shields the pylons; **Kaito & Mega Lucario** hold the main stadium arch!
- `V142 = 3.`

---

## 4. Tag Battle: Clearing the Barrier (`V142 == 3 → 4`)
```
[if !KESTREL_FALLEN]
  (Kestrel vaults the cracked balustrade onto the arena floor, Aegislash hovering gleaming gold at his bare hand — Morwen's Ring glowing bright if given!)
  [portrait: KESTREL, neutral] Nearest. Mum's rule. Move!
  Script: pbRegisterPartner(:RIVAL_KESTREL, "Kestrel", Prismfall::Rival.partner_version(9))
  # Redeemed Kestrel Partner (Lv 95–97: Staraptor, Starter-Evo, Mega Scizor [if ring], Aegislash "Morwen"!)
[else]
  (Juno leaps over the rail beside Tsareena and Mega Gardevoir "Veil"!)
  [portrait: JUNO, angry] Same dock, same fight! Let's go!
  Script: pbRegisterPartner(:RIVAL_JUNO, "Juno", Prismfall::Rival.version_for(7))
BATTLE: TrainerBattle.start(<Foe A>, <Foe B>)
# Two remaining of Quent / Sabine Kroll / Marchetti (if unturned) at Lv 95–98 on cracking :PRISM_ARENA!
(WIN: The final barrier collapses, clearing the path straight to Voss!)
V142 = 4.
```

---

## 5. BOSS 1 — AURELIAN VOSS (`Lv 100` vs. Player Cap `95`, `V142 == 4 → 5`)
```
WARNING: ENGINE CLIMAX BOSS! Aurelian Voss fields Lv 98–100 Pokémon (Your Cap: 95)!
Script: Prismfall::Festival.next_match   # Stage :HIJACK, :PRISM_ARENA cycling!
# AURELIAN VOSS'S "THINGS MEN MADE" TEAM (Lv 98–100 — LOCKED):
#   Klinklang (98) · Magnezone (98) · Porygon-Z (99) · Golurk (99, dredged from Drowned Aurelia!)
#   Archaludon (99) · Ace: Silvally "Project NULL" (100, 3-Bar Boss 114_Boss_VossSilvally.rb!)
#   (Silvally's RKS System shifts Memory Discs dynamically to mirror every active Plate field!
#    If VOSS_FEIGNED in Ch17, Silvally's opening calibration sync falters!)
# Mid-Battle Barks:
#   - "Your mother wilted ten years because a god dropped its furniture on her!"
#   - "I'm the only adult here willing to say it aloud: we don't need heaven!"
```
- **Between Bars 2 & 3 (ONLY if `KESTREL_FALLEN` — `CHOICE :ch21_reach_kestrel`):** Floor panels slide open exposing Fallen Kestrel wired into the Engine conduit!
  - **`reach` (`CAN_REACH_KESTREL`):** Quote Morwen's letter (*"She carried yours. Put it down."*) or hold up Morwen's Ring — Kestrel breaks back into his own eyes and tears himself free (`KESTREL +3, YSOLDE +2, RES +1`)!
  - **`burn`:** Tear the Gauntlet off with your shard (`KESTREL +1, RES -3`; scarred arm, survives).
  - **`let_go`:** Turn back to Voss; conduit burns out (`KESTREL_LOST` → *The Empty Lighthouse*).
- **Voss Defeated:**
```
(Silvally collapses into a scatter of cracked Memory Discs. Voss drops to one knee, harness sparking wildly!)
[portrait: VOSS, angry] No — it doesn't stop just because I lost!
[name: Voss] That was never the design!
(Voss slams his own harness spike straight into the golden cradle's palm!)
[portrait: VOSS, neutral] Then I'LL hold it!
V142 = 5.
```

---

## 6. Arceus Descends & Valen Holds the Ring (`ARC-1` Shots 3–4, `V142 == 5 → 7`)
```
[anim: white sky tears open overhead; agonized Arceus dragged into 18 golden locks; arena shifts to :BLEED!]
(All eighteen chains snap taut around the wheel of empty sockets. Blinding violet Bleed floods the caldera!)
[portrait: VOSS, shocked] [emote: exclaim] (face bathed in blinding white) It's — it's beautiful —
(Arceus turns its head. A spear of pure Judgment drops straight onto Voss's harness!)
> Shield Voss with your Legend shard. (shield)
  Script: pf_choose(:ch21_spare_voss, :shield)   # RES +2, PC_SPARED_VOSS = true!
  (Your chest shard flares; Judgment breaks across it like surf on granite. Voss is thrown clear, battered, alive.)
> Let Judgment fall. (let_judge)
  Script: pf_choose(:ch21_spare_voss, :let_judge)   # RES -1
  (White light drops. Only a fading silhouette reaching upward lingers on the scorched stone.)
V142 = 6.

(A lethal Bleed shockwave swells straight toward forty thousand terrified citizens in the stands!)
(Calmly, Sovereign Valen picks up the cracked Crown, sets it on his head, and walks into the blazing Concordance Ring beside Zygarde Complete! He grips two roaring pylons — one flesh hand, one solid crystal!)
[if ILSA_RECONCILED]
  (Ilsa — earmuffs gone forever — and Sigrun plant their hands solidly on Valen's shoulders!)
  [portrait: ILSA, neutral] I've got you, Father. Little owl's got you.
[portrait: VALEN, neutral] (through clenched teeth, eyes locked on heaven) Go. Free it.
[name: Valen] I'll hold the door. I've had thirty years of practice.
V142 = 7.
```

---

## 7. BOSS 2 — THE BOUND GOD: **18-PLATE ARCEUS** (`V142 == 7 → 8`, `S159` — Key Event 2)
```
Script: Prismfall::Festival.next_match   # Stage :ARCEUS (:ARCEUS_FINALE, 6 Bars × 3 Locks!)
# Variant by Engine Cracks & Resonance: Bound / Miscalibrated / War / Gilded (Bad Ending if un-sabotaged!)
```
**Six Multi-Bar Phases × Three Plate Locks in EXACT Reboot Gym 1–18 Order (`story/11_FINALE_LINES.md`):**
| Bar | Three Wardens & Plates | Release vs. Refusal Rule (`11_FINALE_LINES.md`) |
| :-: | :--- | :--- |
| **1** | **1. Kaito** (`Fist`) · **2. Dorian** (`Blank`) · **3. Tamsin** (`Insect`) | Consenting Wardens open their hands cleanly (zero buff); Refusing Wardens grip their pylon (`+1` all stats to Arceus for that bar!). |
| **2** | **4. Marisol** (`Splash`) · **5. Rook** (`Zap`) · **6. Sahar** (`Earth`) | Exact 18 Release Lines & 18 Refusal Lines run verbatim from `story/11_FINALE_LINES.md`! |
| **3** | **7. Corvin** (`Toxic`, clutching `pf_wenlow_tin`!) · **8. Brann** (`Flame`) · **9. Juno** (`Meadow`, Ogerpon beside her!) | Juno is always first in her bar to open her hand: *"Verdance has never had an autumn. I'd like to see one."* |
| **4** | **10. Anja** (`Icicle`) · **11. Odessa** (`Sky`) · **12. Ilsa** (`Mind`) | Ilsa keeps one bare hand steady on Valen's crystal shoulder if reconciled. |
| **5** | **13. Bastian** (`Stone`) · **14. Ysolde** (`Spooky`, Redeemed Kestrel placing his hand over hers!) · **15. Magnus** (`Iron`) | **Bastian Selective-Deafness Payoff:** Pip asks if Grandad heard Arceus speak — Bastian: *"Every word. For thirty years. Don't tell Hollis."* |
| **6** | **16. Nyx** (`Dread`) · **17. Celestine** (`Pixie`) · **18. Sigrun** (`Draco`) | **Celestine sings clearly:** *"Not chained, not broken, not bought, not crowned — given back, as a gift is found!"* Forty thousand voices join her across the stadium! |

- `Switch S159 CH21_FINALE_DONE = ON. V142 = 8.`

---

## 8. Valen's Passing, Arceus Speaks & Authored PC Speech #4 (`V142 == 8 → 10`)
*(All main-route paths except Gilded Chain)*
```
(Lock 18 shatters into soft white feathers of light. Inside the quiet Ring, Valen's crystal turns not to glass, but to warm, rising light.)
[if ILSA_RECONCILED]
  [portrait: VALEN, happy] (softly, to Ilsa without turning) Little owl.
[portrait: VALEN, happy] (to you — the only time he ever uses your name) \PN.
(He dissolves into quiet light. The empty Sovereign's Crown drops gently to the flagstones, rolls twice, and rests still.)
V142 = 9.

(Freed and radiant, Arceus hovers above the Ring — whole save for one empty splinter-space at its heart. Painlessly, the colorless shard drifts out of your chest to meet the Crown's crystal. The Legend Plate rings whole!)
(Kneeling where Valen stood, Ilsa removes her silence completely — letting forty thousand citizens hear Arceus's voice clearly across Crownhaven.)
[name: Arceus] Little light. You have carried me far.
[name: Arceus] They call this my blessing. I have never once been asked.
[name: Arceus] Return my heart and the eighteen with it — or keep what was borrowed.
[name: Arceus] I will not take what is not given.
```

### **THE SPOKEN FINAL CHOICE (`CHOICE :ch21_final` — Authored PC Speech #4!)**
```
> "Go home. Take them with you." (return)                         [always]
  Script: pf_choose(:ch21_final, :return)
  \pf[PLAYER,neutral] Go home. Take them with you.
> "I'll keep them. I'll keep everyone safe." (keep)              [always]
  Script: pf_choose(:ch21_final, :keep)
  \pf[PLAYER,neutral] I'll keep them. I'll keep everyone safe.
> (Hesitate.) (borrowed)                                          [BORROWED_OPEN]
  Script: pf_choose(:ch21_final, :borrowed)
  [if KESTREL_BEARS]
    [portrait: KESTREL, neutral] Not you. Let me be nearest.
  [else]
    [portrait: SIGRUN, neutral] Not you. I was relieved once. Never again.
> "Stay. Stay and power the world." (concord)                     [CONCORD_OPEN]
  Script: pf_choose(:ch21_final, :concord)
  \pf[PLAYER,neutral] Stay. Stay and power the world.
> "No. No more gods." (unmake)                                    [UNMAKE_OPEN]
  Script: pf_choose(:ch21_final, :unmake)
  \pf[PLAYER,angry] No. No more gods.
```
- **Homecoming Boon (`CHOICE :ch21_boon`, on `:return` paths):** Before the Plates rise, the seven crowns kneel for your one binding Champion's Boon: **End all war reparations** / **Seat Nadir permanently on every council** / **Dissolve the Sovereign Seat forever**.
- `Script: Prismfall.trigger_ending` · `V142 = 10.`

---

## 9. Main Story Endings → **CHAMPION UNLOCKED: CAP `100`!**

### **CANON GOOD ENDING — *Homecoming* (`END_HOMECOMING`)**
*(Triggered by `:return` + Wardens' Consent `>= 12` + Harmony `>= +2` + Kestrel alive!)*
1. **The Ascent & The Wakings (`ARC-1` Shot 7):** Arceus lifts skyward with all eighteen Plates as gentle golden rain washes Crownhaven clean. Across Velmora, the dreaming Fixed awaken:
   - **Lowlight Alley:** **Dex** blinks awake mid-sentence (*"—and THAT'S why my sister says I talk too much!"*) just as **his ecstatic Yamper tackles him straight off his feet into the fizz cans** while Rook cries laughing!
   - **Verdance Bride Tree:** **Aunt Elin** opens her eyes in Rowan & Juno's arms as Verdance's very first golden autumn leaves drift down — **and Juno's Ever-Bloom wreath finally wilts peacefully into soft petals!**
   - **Mirefen Quiet Ward & Marrowgate:** The sleeping Ward wakes to Corvin's stunned smile; **Kaito & Mega Lucario** swing Marrowgate's iron gate wide open as ten-year-Fixed souls dissolve into soft evening light.
   - **Plain Velmora Imprints On You:** Alone on the empty arena floor beside a dropped Meridian scanner, a quiet chirp sounds — **the screen prints a faint, warm, ordinary color.** For the first time in your life, the plain, un-miracled land has imprinted on *you*.
2. **One Year Later — *Festival of Seasons* (Fallmorn, AF 301):**
   - **Rook & Tamsin** cut the silk ribbon on their joint **Loom & Sound Studio** (zero sponsors!).
   - **Ysolde** offers Gravenmoor's Ghost Warden seat to **Redeemed Kestrel** while **Hesper Vane** finally boards the ferry to visit Morwen's grave!
   - **Bastian Ore** passes peacefully in his chair *"with nothing in his keeping"*, Pip holding his hand.
   - **Celestine** stands joyfully beneath Gloaming's very first star-filled midnight sky.
   - **Corvin's Final Invoice:** Mailed neatly to Pilgrim's Rest — *"Item: one (1) world, saved. Paid in full. Total: ₽0."*
   - **Voss's Sunrise (if `PC_SPARED_VOSS`):** In a quiet wheelchair on the Basilica roof under guard, Voss watches one un-powered morning sun rise over an un-chained world.
   - **Comedy Epilogue — `"Lecture Forty"` (`15_COMEDY.md` §4):**
     ```
     [portrait: LARCH, neutral] Lecture forty. You fought God.
     [portrait: LARCH, angry] [emote: anger] I had it WRITTEN DOWN! Right under "lick a Lattice"!
     [portrait: LARCH, crying] Your mother asked me for one thing—
     > You kept me.
     [portrait: LARCH, crying] ...Drink your tea.
     (You finally take a full sip of Larch's kelp tea.)
     > It's disgusting.
     [portrait: LARCH, happy] I know.
     ```
   - **Final Scene — Ferrow's Landing Ferry Rail:** The quarantine lifts! Ships sail freely across Hallow Strait again. Leaning on the *Dovetail*'s timber rail, you hear **Captain Edda** bark fondly behind you: *"Don't lean on my rail like that, sprog."*
   - **★ `END_GOLDEN_DAWN` (*Golden Dawn — True Best Ending* · requires `Homecoming` + Secret K5 Gauntlet `S_KESTREL_MEMORY_CLEAR` + `ILSA_RECONCILED`):** Kestrel stands bare-handed beside you and Juno at the 18-Plate Chord from Turn 1; Morwen's restored name rings across the Wayfarer Sanctuary bell at dawn; and the final epilogue shot frames all three childhood friends watching the *Dovetail* sail into an un-quarantined Velmora!

### **Earned Alternate Endings (`10_CHOICES_ENDINGS.md` §5)**
- **`END_UNFINISHED` (*Homecoming, Unfinished*):** `:return` with Consent `< 12` or Harmony `< +2` — plays each refusing city's *Last Shatter* slide from `11_FINALE_LINES.md` §3.
- **`END_EMPTY_LIGHTHOUSE` (*The Empty Lighthouse*):** `:return` with `KESTREL_LOST` — Hesper lights an unneeded lamp every night; you carry Kestrel's sheathed `Aegislash`.
- **`END_LONG_VIGIL` (*The Long Vigil*):** `:keep` — you wear the mended Crown; ten years later, the first crystal forms on your hand beside Juno and Kestrel.
- **`END_BORROWED_CROWN` (*The Borrowed Crown*):** `:borrowed` — Kestrel or Sigrun bears the Crown in your stead as you sail free.
- **`END_CONCORD_DAWN` (*Concord Dawn*):** `:concord` or `:ch21_hand = :take` — Arceus half-bound powering Zenith; Celestine closes: *"Once upon a time a god was kept in a box. It was quiet. For a while."*
- **`END_HOLLOW_SPRING` (*The Hollow Spring*):** `:unmake` — Plates shattered in one violent night; broken but free forever.
- **`END_GILDED_CHAIN` (*The Gilded Chain* — Canon Bad Ending):** Un-sabotaged Arbiter Engine holds; you become *"the Sovereign Who Sleeps"* above Crownhaven; final shot of Voss's chipped mug steaming. *(No Post-Game.)*

```
CREDITS ROLL!
[if ending != :END_GILDED_CHAIN]
  SYSTEM: CHAMPION STATUS ACHIEVED — PLAYER LEVEL CAP RAISED TO 100!
  Switch S160 POSTGAME = ON.
  → Continues directly in story/41_SCRIPT_POSTGAME.md ("Fallmorn — Cap 100 Post-Game")!
```
