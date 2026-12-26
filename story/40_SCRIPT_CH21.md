# Script: Chapter 21 — "The Shattered Crown & The 18-Plate Chord" (Coronation Hijack, Voss Lv 100 & Silvally, Valen's Sacrifice, 18-Plate Arceus & Main Endings → Unlocks Cap 100!)

> **SUPERSEDED (2026-12-26).** This is the story before the December reboot: do not build, cite or review from it. The built story is `story/50` to `70_REBOOT_SCRIPT_*.md`; the story that ships is v8 (`CANON.md` section 3). See `CANON.md` at the repository root.

> **Final playable script** for Chapter 21 (**Act V — Sovereign Finale**, 2026-12-10 Story Buff-Up).
> **Maps:** The Meridian Prism Arena (floor, Concordance Ring, stands, machine-gallery, broadcast gantry, Meridian box) and the Crownhaven caldera, followed by Ending Vignettes across Velmora (Lowlight Alley, Verdance Bride Tree, Mirefen Quiet Ward, Marrowgate, Glassfall Scar, Basilica Roof, Ferrow's Landing rail).
> **Level Cap & Champion Unlock Law (LOCKED):** You fight **Voss (`Lv 100`, Ace `Silvally "Project NULL"`)** and **18-Plate Bound Arceus** while still at Festival **Cap `95`**! Clearing Chapter 21 crowns you Champion and **UNLOCKS PLAYER LEVEL CAP `100`** for the entire Post-Game!
> **100% Pokémon-World Soul:** Strictly Pokémon-native combat throughout the hijack, allies montage, and climax — every intervention runs through Pokémon, Moves, Fields, Plates, and Lattice relays!
> **Order:** Follows `story/39_SCRIPT_CH20.md` (immediately after defeating Grand Final Sovereign Valen `Lv 100`!). `story/41_SCRIPT_POSTGAME.md` (*Cap 100 Post-Game*) follows.
> **Sources:** `08_ACT_V.md`, `10_CHOICES_ENDINGS.md` §5, **`11_FINALE_LINES.md`** (ALL 18 Release lines & ALL 18 Refusal lines reproduced **100% VERBATIM** in exact Reboot Gym 1–18 order!), `13_CUTSCENES.md` (`ARC-1`), `15_COMEDY.md` (STRICT NO-JOKES ZONE until Homecoming Epilogue `"Lecture Forty"`!).

## Conventions
- **Zero Narration Boxes:** All action, staging, camera cuts, and Pokémon cries live strictly in `[bracketed stage directions]`, never printed as prose narration boxes.
- **STRICT NO-JOKES ZONE:** Zero jokes, emote pops, or comic gags from the Coronation (`V142 = 0`) all the way through Arceus's departure! Only **Homecoming Epilogue `"Lecture Forty"`** (`15_COMEDY.md` §4) restores warmth after the credits/montage.
- **Festival Manager:**
  - Hijack Boss: `Prismfall::Festival.next_match` (Stage `:HIJACK`, Voss `Lv 100` or Quent if `VOSS_DISCREDITED`).
  - True Finale: `Prismfall::Festival.next_match` (Stage `:ARCEUS`, `:ARCEUS_FINALE`, 6 Bars × 3 Locks in exact **Reboot Gym 1–18 Order**!).
- **Counter `V142` (`CH21_STEP`):** `0` Coronation (`:ch21_crown`) · `1` Hijack & Larch vs. Voss (`ARC-1`, `:ch21_hand`) · `2` 11-Lamp Allies Montage · `3` Tag Battle (PC + Kestrel/Juno vs. Quent & Kroll) · `4` Voss `Lv 100` Boss & Silvally Bar-3 Hesitation (`:ch21_reach_kestrel`) · `5` Arceus Descends (`:ch21_spare_voss`) · `6` Valen Holds the Ring & Friends' Farewells · `7` 18-Plate Arceus Won (`S159`) · `8` Valen's Passing · `9` Starter & Arceus's 18 Pokémon Memories (`:ch21_final`, `:ch21_boon`) · `10` Ending Runs & **Cap `100` Unlocked (`S160`)**!
- **State Set Here:** `S159 CH21_FINALE_DONE`, `S160 POSTGAME` (all endings except *The Gilded Chain*), `PC_SPARED_VOSS`, Champion Level Cap **`100`** unlocked! Keys: `:ch21_crown`, `:ch21_hand`, `:ch21_reach_kestrel`, `:ch21_spare_voss`, `:ch21_final`, `:ch21_boon`. Game Over: `GO_HIS_HAND`.

---

# CHAPTER 21 — "The Shattered Crown & The 18-Plate Chord"

**Chapter start:** `V102 = 21`, `V142 = 0`. *(Picks up directly from Valen's Grand Final defeat on Day 7!)*

---

## 1. The Coronation (`V142 == 0 → 1`)
```
[The Prism Choir rises together in white robes across the high loft. Forty thousand citizens hush into breathing silence as Sovereign Valen Corrigan lifts the cracked silver Crown from his white hair — thin golden light trickling through the AF 290 fissure — and walks slowly inside the Concordance Ring to face you.]
[Your foreign Starter stays one quiet step behind your left ankle, staring warily toward the golden pylon floor.]
[portrait: VALEN, neutral] Quietly, just between us two... I'm sorry this fell on your shoulders, child. Hold still.
> Kneel. (kneel)
  Script: pf_choose(:ch21_crown, :kneel)
> Stand tall. (stand)
  Script: pf_choose(:ch21_crown, :stand)
> Step back. (step_back)
  Script: pf_choose(:ch21_crown, :step_back)
[Valen lifts the cracked Crown inches above your brow —]
[SFX: DEAFENING 18-TONE SCREAM! Every single Plate pylon around the Meridian Prism Arena shrieks at once!]
V142 = 1.
```

---

## 2. The Hijack & Larch vs. Voss (`ARC-1` Shot 1, `V142 == 1 → 2` — Key Event 1)
```
[anim: all 18 stadium rings flare blinding gold inward; the central limestone flagstones shear clean apart!]
[Up from the dark sub-gallery rises the colossal golden Keystone Cradle dredged from Drowned Aurelia — giant open palm upturned to the sky! Eighteen blazing golden Lattice chains burst from the Plate pylons, slamming shut across every exit tunnel in the stadium!]
[The cracked Crown tears straight out of Valen's hands into the golden cradle's palm; a wrenching colourless chord drags you onto one knee beside the plinth while your foreign Starter braces its shoulder hard against your ribs!]
[Descending smoothly from the Meridian box on a humming brass-and-Lattice harness comes Aurelian Voss — Silvally ("Project NULL") dropping cleanly onto the flagstones at his heel.]
[if !VOSS_DISCREDITED]
  [portrait: VOSS, neutral] You carried my key through eighteen doors, \PN.
  [name: Voss] Now let forty thousand witnesses watch what it opens.
[else]
  [Not Voss — Dr. Percival Quent, giggling wildly in Voss's brass harness while Aurelian Voss stands pale and locked behind glass in the box!]
  [portrait: QUENT, happy] Oh, look at those harmonic spikes! Aurelian never let me drive the real throttle!

[Footsteps ring fast across the cracked stone! Professor Imelda Larch vaults over the low broadcast rail straight onto the arena floor — dark 11-lamp Engine board tucked tight under her left arm, grey braid undone by the wind, stopping ten paces across the golden cradle from Aurelian Voss.]
[portrait: LARCH, angry] Shut the relays down, Aurelian! Right now — look at what your coils are doing to a fifteen-year-old!
[Voss freezes for one fraction of a second. Even with forty thousand eyes watching, his polite mask drops into quiet, bitter familiarity.]
[portrait: VOSS, sad] ...Hello, Imelda. Twenty years, and you still walk onto live conduits without insulated boots.
[portrait: LARCH, angry] Twenty years ago we shared two cheap brass notebooks in a rented attic over Rimeholt!
[name: Larch] Remember those margins, Aurelian?! We swore we were going to warm every cold nursery in Isenmar without asking a single king for permission!
[portrait: LARCH, sad] And the night I found the Bleed curve — the night I proved your Lattices were bleeding the Plates dry — I left the graph on your desk and begged you to stop!
[portrait: VOSS, angry] You walked out, Imelda! You folded your coat, packed your kelp tea, and walked out to a coastal lighthouse while Rimeholt's winter gauges dropped twenty below!
[name: Voss] Somebody had to stay in the room and keep the lights on! Somebody had to finish the equation instead of writing footnotes while children froze!
[portrait: LARCH, angry] You didn't keep the lights on, Aurelian — you wired a fifteen-year-old into the fuse box!
[name: Larch] You traded our notebooks for your ancestor's chain! And you forgot one thing about teaching me how you wire a Lattice —
[Larch slaps the brass master switch on her 11-lamp board! Green and amber bulbs flash alive down the panel!]
[portrait: LARCH, smug] — I remember EVERY single breaker you ever drew!

[Voss's eyes narrow one millimeter at the glowing board, then turn calmly back to you. He steps beside the golden cradle and extends one bare, open hand.]
[portrait: VOSS, neutral] Stand up, \PN. Stand beside me before Imelda's friends tear the floor out from under all of us.
[name: Voss] It doesn't have to hurt. Hold the cradle willingly, and Velmora never bleeds again.
[if VOSS_ACCEPTED]
  > Take Voss's hand. (take)
    Script: pf_choose(:ch21_hand, :take)
    [You stand and lay your hand inside his. Instantly the Arbiter Engine's harsh gold softens to steady, humbling amber. Arceus is never fought.]
    → Trigger Ending: Prismfall.trigger_ending(:END_CONCORD_DAWN)
  > Refuse his hand. (refuse)
    Script: pf_choose(:ch21_hand, :refuse)
    \pf[PLAYER,angry] I'm not your fuse, Voss. Let the Plates go!
    [portrait: VOSS, sad] [emote: dots] ...You promised me in Aurelia.
    [portrait: VOSS, neutral] Pity. Then we calibrate the hard way.
[else]
  > Take his hand.
    Script: Prismfall.game_over(:GO_HIS_HAND)
    # Epitaph: "It didn't hurt. That was the cruelest part."
  > Refuse.
    \pf[PLAYER,angry] Never!
    [portrait: VOSS, neutral] Then hold fast to your boots, \PN.
V142 = 2.
```

---

## 3. The 11-Lamp Allies Montage (`ARC-1` Shot 2, `V142 == 2 → 3`)
*(100% Pokémon-Native! Rapid 1.5s cuts across Velmora as Professor Larch's 11-lamp console lights every Engine crack you earned across 200 hours!)*
```
[Lamp 1 — if ROOK_CUTS_GRID: Lumen Spire sub-station. Rook Calder grins beside his crackling Rotom and throws the massive main copper breaker down with both hands!]
[portrait: ROOK, happy] First time Lumen's been dark in ten years, Rotom — kinda pretty without the ads, right?!
[SFX: Power surge drops across Prism Arena! Voss's Engine sputters violently!]

[Always — Arena upper bleachers. Shattering skylight crystals rain straight toward terrified families until Tamsin Loom leaps atop the rail beside her Galvantula!]
[portrait: TAMSIN, angry] Galvantula — Electroweb, double-weave, NOW! Nobody's getting cut under my banners!
[Luminous golden silk nets snap taut overhead, catching every falling crystal shard cleanly!]

[Lamp 2 — if NYX_PRECISE: Sub-arena relay tunnel. Nyx Calloway consults her oilskin schematic while Umbreon illuminates one blue switch and Weavile slices the exact feeder cable clean!]
[portrait: NYX, smug] Paid in full, sweetheart. Sweet dreams to your grid, Aurelian.
[else: Nyx's Umbreon, Weavile, and Zoroark smash straight through a Meridian guard squad in a hail of sparks — exhausting, costly, zero lamp.]
[portrait: NYX, angry] Told you I'd ruin a perfectly good velvet coat doing this the sloppy way!

[Lamp 3 — if MAGNUS_KEPT_FAITH: Sub-gallery turbine room. Magnus Strade slams his steel prosthetic hand onto the Arbiter Engine's main safety governor and wrenches the housing clean off its bolts!]
[portrait: MAGNUS, neutral] Tolerances exceeded by moral failure. No machine I built will kill a child. Go, \PN!

[Lamp 4 — if MARCHETTI_TURNED: Arena concourse. Commander Helene Marchetti grabs the Directorate comms handset beside her uncollared Houndoom.]
[portrait: MARCHETTI, angry] All Directorate squads — stand down and pull off every Synchro-Collar immediately! Not for this! Never for this!

[Lamp 5 — if TELEMETRY_SABOTAGED: Arena floor. Larch waves her blazing lamp-board high in triumph!]
[portrait: LARCH, happy] It's miscalibrated, Aurelian! Quarter-tone flat on all eighteen seals! Your precious locks are reaching for a note that isn't there!

[Lamp 6/7 — Calla's Schematics (:ch20_calla): One lamp lights cleanly (:shelter), or two lamps blaze side by side (:send_back — Larch lays two fingers gently on the second glass bulb in silent grief).]

[Caldera Sky — Always + War Outcomes: Blinding white fire splits the storm clouds as Sigrun Ashfall dives straight through Meridian's airship cordon atop Reshiram and Mega Salamence!]
[portrait: SIGRUN, angry] Clear the caldera! Anyone flying Meridian brass gets grounded right now!
[if DOMINAR_SWAYED]
  [Behind her roar thirty crimson Ashkaar dragon-wings led by Dominar Hrothgar on Hydreigon!]
  [portrait: HROTHGAR, angry] Dragons break chains! Follow my daughter!
[if WAR_STOPPED]
  [Beside Ashkaar's dragons glide Anja Sorrel's frost-horn riders and Odessa Gale's Corviknight courier wings lifting panicked citizens off the upper roofs, while Marisol and Edda steer evacuation barges out of Lower Crownhaven!]
  [portrait: ANJA, happy] Never thought I'd fly wing-to-wing with Hrothgar Ashfall — try keeping up, old lizard!
  [portrait: ODESSA, smug] Clear the rooftop, people — Gale Post express flies free today!
  [portrait: MARISOL, angry] Hold the stern line steady, Edda — everybody climbs aboard, zero stragglers left on the pier!
  [portrait: EDDA, happy] Been hauling strays out of this bay thirty years, Warden — pull the rope!

[The Pylons & Main Arch — Lantern Hollow (if LANTERN_HOLDS, led by Rowan / Teo / Thistle & Wick) shields the outer pylons while Kaito Ren plants his feet dead center inside the shattered main gate beside Mega Lucario!]
[if ROWAN_ALIVE]
  [portrait: ROWAN, neutral] No masks today, Lanterns! Shield the Wardens — keep those pylons clear!
[if TEO_SAVED]
  [portrait: TEO, happy] Heard you, old man! Ebbmouth's got the west gate!
[portrait: KAITO, angry] Nobody's locking another gate while I'm breathing! Lucario — hold the arch!
V142 = 3.
```

---

## 4. Tag Battle: Clearing the Barrier (`V142 == 3 → 4`)
```
[Between you and Voss's humming cradle platform stands the last Directorate barrier squad blocking the cracked flagstones.]
[if !KESTREL_FALLEN]
  [Kestrel Vane vaults clean over the shattered marble balustrade onto the arena floor right beside you! Aegislash ("Morwen") chimes radiant gold into his bare palm — Morwen's Keystone Ring blazing bright if given — and his black coat flares behind him!]
  [portrait: KESTREL, smug] Nearest. Mum's rule, remember?
  [portrait: KESTREL, neutral] You save your breath for Voss — we'll punch straight through his lackeys together! Move!
  Script: pbRegisterPartner(:RIVAL_KESTREL, "Kestrel", Prismfall::Rival.partner_version(9))
  # Redeemed Kestrel Partner (Lv 95–97: Staraptor, Starter-Evo, Mega Scizor [if ring], Aegislash "Morwen"!)
[else]
  [Juno Hale leaps straight over the stone rail beside Tsareena "Sweetpea" and Mega Gardevoir "Veil", Aunt Elin's wreath blazing in the golden wind!]
  [portrait: JUNO, angry] Same dock, same team, \PN! Nobody touches my best friend — let's go!
  Script: pbRegisterPartner(:RIVAL_JUNO, "Juno", Prismfall::Rival.version_for(7))
[if !KROLL_EXPOSED_CH13]
  [portrait: KROLL, smug] Aww, how sweet — the runaway prodigy brought a babysitter! Shut them down!
[portrait: QUENT, happy] Keep the harmonic field stable, everyone — we're thirty seconds from history!
BATTLE: TrainerBattle.start(<Foe A>, <Foe B>)
# Two remaining of Quent / Sabine Kroll / Marchetti (if unturned) at Lv 95–98 on cracking :PRISM_ARENA!
[WIN: The final golden lattice barrier shatters into drifting sparks, clearing the marble straight to Aurelian Voss and Project NULL!]
[if !KESTREL_FALLEN]
  [portrait: KESTREL, happy] Path's open! Go finish Voss — I've got your back!
[else]
  [portrait: JUNO, neutral] Go, \PN! Sweetpea and I will keep the floor clear!
V142 = 4.
```

---

## 5. BOSS 1 — AURELIAN VOSS (`Lv 100` vs. Player Cap `95`, `V142 == 4 → 5`)
```
[Voss strips off his charcoal jacket cleanly, revealing the humming golden Lattice-harness locked directly across his shoulders. Silvally ("Project NULL") steps forward onto the trembling tiles, eighteen Meridian Memory Discs rotating in a shining halo around its collar.]
[portrait: VOSS, neutral] Magnificent work, Imelda. Magnificent friends, \PN. Truly — if friendship heated winter boilers, Velmora would never have needed House Aurel.
[portrait: VOSS, angry] Yet watch what happens when idealism meets real voltage! Project NULL — show them humanity's answer to heaven!

WARNING: ENGINE CLIMAX BOSS! Aurelian Voss fields Lv 98–100 Pokémon (Your Cap: 95)!
Script: Prismfall::Festival.next_match   # Stage :HIJACK, :PRISM_ARENA cycling!
# AURELIAN VOSS'S "THINGS MEN MADE" TEAM (Lv 98–100 — LOCKED):
#   Klinklang (98) · Magnezone (98) · Porygon-Z (99) · Golurk (99, dredged from Drowned Aurelia!)
#   Archaludon (99) · Ace: Silvally "Project NULL" (100, 3-Bar Boss 114_Boss_VossSilvally.rb!)
#   (Silvally's RKS System shifts Memory Discs dynamically to mirror every active Plate field!
#    If VOSS_FEIGNED in Ch17, Silvally's opening calibration sync falters!)
# Mid-Battle Barks:
#   - [bubble: VOSS, angry] "Your mother wilted ten years across the sea because a god dropped its furniture on her!"
#   - [bubble: VOSS, neutral] "I am the only adult in this arena willing to say it aloud: we do not need heaven!"
```

### **Silvally's Bar-3 Hesitation (`114_Boss_VossSilvally.rb` — Payoff From Ch17 Sun Court!)**
```
[BAR 3 BREAK TRIGGER: Voss slams his palm onto the overdrive dial! All eighteen Memory Discs shriek white-hot around Silvally's neck as its synthetic aura spikes wildly toward an overloaded Multi-Attack!]
[portrait: VOSS, angry] Full output, NULL! Burn through the interference and pin their shard to the cradle!
[Silvally lunges forward — and stops DEAD two paces short of YOUR foreign NULL Starter!]
[Your Starter does not flinch, does not snarl, does not draw back — standing steady on the cracked marble, lifting its chin in the exact calm silence from Drowned Aurelia's Sun Court!]
[SFX: Low, trembling harmonic chime! Silvally's frantic eighteen-color RKS crest stutters, drops clean out of Meridian sync, and pulses once in quiet, colorless recognition — the caged outsider refusing to strike the free outsider!]
[Silvally turns its crested head back toward Aurelian Voss and lets out a soft, pleading metallic whine — hesitating one full, unmistakable turn!]
[portrait: VOSS, shocked] ...What are you doing?! Execute the protocol!
[portrait: VOSS, angry] I forged every cell in your spine to outgrow mercy — MOVE, NULL!
[Overloaded coils force Silvally back into the fray as three Memory Discs crack aloud across the tiles — leaving a clean opening for your final strike!]
```

### **Between Bars 2 & 3 (ONLY if `KESTREL_FALLEN` — `CHOICE :ch21_reach_kestrel`)**
```
[Floor panels groan apart beside the cradle, exposing Fallen Kestrel slumped inside Voss's sparking backup conduit — his fused Meridian Gauntlet glowing white-hot against his arm!]
[portrait: KESTREL, sad] ...\PN? Don't look... I let him put the cage back on...
> Reach him with Morwen's truth or Ring. (reach)   [if CAN_REACH_KESTREL]
  Script: pf_choose(:ch21_reach_kestrel, :reach)   # KESTREL +3, YSOLDE +2, RES +1
  \pf[PLAYER,sad] She carried your name so you wouldn't carry hers, Kestrel! Put the Gauntlet down and come out!
  [Kestrel's eyes focus sharply; with a ragged shout he wrenches the conduit bolts free and staggers out onto the tiles alive!]
  [portrait: KESTREL, crying] ...Damn it, \PN. You never quit on anybody, do you?
> Burn the Gauntlet off with your shard. (burn)
  Script: pf_choose(:ch21_reach_kestrel, :burn)    # KESTREL +1, RES -3; scarred arm, survives
  [A harsh colorless flash splits the brass latches cleanly; Kestrel drops groaning onto the stone, alive.]
> Let go and turn back to Voss. (let_go)
  Script: pf_choose(:ch21_reach_kestrel, :let_go)  # sets KESTREL_LOST → The Empty Lighthouse
  [portrait: KESTREL, sad] ...Okay. Go finish it...
  [The conduit arc flares silent white and dies.]
```
- **Voss Defeated:**
```
[Silvally drops gently onto its forelegs amid a ring of cracked, cooling Memory Discs — looking up once at your foreign Starter with quiet relief before retreating into its Poké Ball. Aurelian Voss falls hard to one knee, brass harness spitting blue sparks across the stone!]
[portrait: VOSS, angry] No — NO! You think an engine stops turning just because the engineer falls down?!
[name: Voss] That was NEVER the design! If neither you nor Valen will hold the sky —
[Before Larch can shout, Voss lunges forward and drives his own sparking harness spike straight into the open palm of the golden Keystone Cradle!]
[portrait: VOSS, neutral] — then House Aurel will hold it itself!
V142 = 5.
```

---

## 6. Arceus Descends & Valen Holds the Ring (`ARC-1` Shots 3–4, `V142 == 5 → 7`)
```
[anim: Crownhaven's bright sky tears open like wet silk! A blinding white ring of eighteen shattered halos descends in agonized brilliance — ARCEUS dragged straight into the eighteen golden locks as the arena floor fractures into `:BLEED`!]
[All eighteen chains snap razor-taut around the immense wheel of empty sockets. Blinding violet Bleed floods the caldera!]
[portrait: VOSS, shocked] [emote: exclaim] Look up, Imelda... look at that geometry... It's — it's magnificent —
[Arceus turns its luminous brow downward. A descending spear of pure white JUDGMENT locks straight onto Aurelian Voss's sparking harness!]
> Shield Voss with your Legend shard. (shield)
  Script: pf_choose(:ch21_spare_voss, :shield)   # RES +2, PC_SPARED_VOSS = true!
  [You leap forward beside your Starter; your colorless chest scar flares bright white! Judgment splits across your aura like surf over granite, hurling Voss clear onto the flagstones — scorched, broken, breathing.]
  [portrait: LARCH, shocked] ...You saved him. After everything, you stepped in front of him!
> Let Judgment fall. (let_judge)
  Script: pf_choose(:ch21_spare_voss, :let_judge)   # RES -1
  [Blinding white light drops straight onto the cradle. When the glare fades, only a scorched shadow reaching upward lingers on the stone.]
V142 = 6.

[A roaring violet Bleed shockwave swells outward across the arena floor — rushing straight toward forty thousand trapped citizens in the bleachers!]
[Calmly, without a single tremor in his step, Sovereign Valen Corrigan lifts the cracked Crown off the flagstones, sets it gently on his white hair, and walks straight into the blazing Concordance Ring beside Zygarde Complete Forme! He grips two screaming Plate pylons — one warm flesh hand, one solid crystal arm!]
[Around the edge of the blinding Ring, his oldest friends rush to the barrier line — held back by the roaring pressure wave:]
[portrait: BRANN, crying] VALEN! You stubborn old bastard — get out of that Ring! Don't you dare make me forge your monument!
[portrait: VALEN, happy] Plain dark iron, Brann. No statues. You always hated carving faces anyway.
[portrait: KAITO, sad] Sovereign! One last gate — and this time we're holding it open!
[portrait: VALEN, neutral] Good man, Kaito. Tell Marrowgate I'm sorry I waited thirty years to say it.
[if ILSA_RECONCILED]
  [Provost Ilsa Marr — earmuffs gone forever — steps straight through the pressure gust beside Sigrun Ashfall, planting both bare hands solidly onto Valen's trembling shoulders!]
  [portrait: ILSA, neutral] I've got you, Father. Little owl's got you. Don't you let go till they're through!
  [portrait: SIGRUN, neutral] Hold the door, old man — I'll carry what's left!
[else]
  [Sigrun Ashfall plants her boots beside the pylon edge, Salamence bracing its wings against the violet gale.]
  [portrait: SIGRUN, angry] Hold the line, Sovereign! Move, \PN!
[Valen looks straight past the blinding light into your eyes, smiling gently through clenched teeth.]
[portrait: VALEN, neutral] Go, \PN. Free it.
[name: Valen] I'll hold the door. I've had thirty years of practice.
V142 = 7.
```

---

## 7. BOSS 2 — THE BOUND GOD: **18-PLATE ARCEUS** (`V142 == 7 → 8`, `S159` — Key Event 2)
```
Script: Prismfall::Festival.next_match   # Stage :ARCEUS (:ARCEUS_FINALE, 6 Bars × 3 Locks!)
# Variant by Engine Cracks & Resonance: Bound / Miscalibrated / War / Gilded (Bad Ending if un-sabotaged!)
```
*(ALL 18 Release Lines & ALL 18 Refusal Lines below run **100% VERBATIM** from `story/11_FINALE_LINES.md` in exact Reboot Gym 1–18 order! Whenever a Warden releases, their golden lock opens cleanly; whenever a Warden refuses, Arceus's light wrenches the Plate free in jagged Bleed light, granting `+1` to all stat stages for the next bar while the camera holds two silent seconds on the Warden's empty hands.)*

### **Bar 1 — Locks 1–3 (`Kaito · Dorian · Tamsin`)**
```
[Lock 1 — Fist Plate · Warden Kaito Ren:]
[if CONSENT(KAITO)]
  [Kaito unwraps his taped knuckles and opens his bare palm; Lucario & Sawk bow beside him.]
  [portrait: KAITO, neutral] Zero seals to eighteen. A fist is a promise — and so is an open hand.
[else]
  [portrait: KAITO, sad] I never said Marrowgate out loud. A man who won't open his mouth doesn't get to open his hand.

[Lock 2 — Blank Plate · Warden Dorian Pell:]
[if CONSENT(DORIAN)]
  [portrait: DORIAN, happy] Three hundred years of pageants, darling, and this is the only true scene I ever staged. Exit, pursued by nothing. Lights down.
[else]
  [portrait: DORIAN, sad] You told them the pageant version on record, darling. So did I, for thirty years. I find I can't drop the script on cue.

[Lock 3 — Insect Plate · Warden Tamsin Loom:]
[if CONSENT(TAMSIN)]
  [portrait: TAMSIN, happy] Granny wove a whole village around this thread. I think she'd want me to finish the pattern. Cut the loom.
[else]
  [portrait: TAMSIN, crying] I can't — I can't! The contract's still running and there's nothing left in the village but this silk! I'm sorry —
```

### **Bar 2 — Locks 4–6 (`Marisol · Rook · Sahar`)**
```
[Lock 4 — Splash Plate · Warden Marisol Reyes:]
[if CONSENT(MARISOL)]
  [portrait: MARISOL, neutral] The Ebb ran both ways because of this rock. It'll run one way now, like an honest river. Go on — tides take you.
[else]
  [portrait: MARISOL, angry] My brother's in the river mud because of what these Plates started. It owes Ebbmouth. It stays.

[Lock 5 — Zap Plate · Warden Rook Calder:]
[if CONSENT(ROOK)]
  [Rook glances once toward Tamsin across the Ring and grins.]
  [portrait: ROOK, happy] First time I've ever actually held it. Kinda thought it'd be heavier... Stay charged, wherever you're going.
[else]
  [portrait: ROOK, panic] It's not even mine to hand over! It's in their cradle — I can't reach it — Rotom, I can't reach it!

[Lock 6 — Earth Plate · Warden Sahar Ostrand:]
[if CONSENT(SAHAR)]
  [portrait: SAHAR, neutral] The desert keeps everything. I am asking it, just this once, to give something back.
[else]
  [portrait: SAHAR, sad] I buried the truth once because a badge asked me to. You sided with the badge. I'll keep what the sand gave me.
```

### **Bar 3 — Locks 7–9 (`Corvin · Brann · Juno`)**
```
[Lock 7 — Toxic Plate · Warden Corvin Mott:]
[if CONSENT(CORVIN)]
  [Corvin's gloved fingers brush Wenlow's dented bandage tin inside his coat as Chansey nods beside his knee.]
  [portrait: CORVIN, sad] Dose makes the cure. Three hundred years is rather over the dose. Off you go, dear — Wenlow would have clapped.
[else]
  [A nervous Choir porter grips the pylon in Corvin's empty place.]
  [name: Porter] I — I'm not Doctor Mott. Nobody told me how to let it go!

[Lock 8 — Flame Plate · Warden Brann Holloway:]
[if CONSENT(BRANN)]
  [Brann weeps openly beside his Coalossal, opening both forge-scarred palms to the sky.]
  [portrait: BRANN, crying] Forge it to break right, kid. Forge it to break right.
[else]
  [portrait: BRANN, angry] You handed my guild's Light Stone to a warlord, and now you ask for the flame too? No, kid. Not for you.

[Lock 9 — Meadow Plate · Warden Juno Hale:]
[if CONSENT(JUNO)]
  [Always the first Warden in her bar to open her hand; Ogerpon nods proudly beside Tsareena "Sweetpea".]
  [portrait: JUNO, happy] Verdance has never had an autumn. I'd like to see one.
[else]
  [portrait: JUNO, crying] I let go of Uncle Rowan. I let go of the dock we started on. I'm not giving up the last thing that's mine just because you asked.
```

### **Bar 4 — Locks 10–12 (`Anja · Odessa · Ilsa`)**
```
[Lock 10 — Icicle Plate · Warden Anja Sorrel:]
[if CONSENT(ANJA)]
  [portrait: ANJA, neutral] We'll move south. We've hauled heavier things than a city. Take it before I start counting my grandchildren's toes again.
[else]
  [portrait: ANJA, angry] Rimeholt drowns without it. You threw me to the court for less. Ice remembers.

[Lock 11 — Sky Plate · Warden Odessa Gale:]
[if CONSENT(ODESSA)]
  [portrait: ODESSA, happy] The wind doesn't care who owns it. Never did. Fly home.
[else]
  [portrait: ODESSA, angry] Dead letters are the last words some people ever spoke. You burned one. I don't hand the sky to someone who burns them.

[Lock 12 — Mind Plate · Warden Ilsa Marr:]
[if CONSENT(ILSA)]
  [If reconciled, Ilsa keeps one bare hand steady on Valen's crystal shoulder while Sigrun stands firm beside her.]
  [portrait: ILSA, neutral] I've heard everyone's thoughts except yours. I'd like the quiet. Go.
[else]
  [portrait: ILSA, angry] He's dying on that Ring for a continent that never thanked him. Somebody in this family gets to keep something.
```

### **Bar 5 — Locks 13–15 (`Bastian · Ysolde · Magnus`)**
```
[Lock 13 — Stone Plate · Warden Bastian Ore:]
[if CONSENT(BASTIAN)]
  [portrait: BASTIAN, happy] First time in three centuries a Warden's had nothing in his keeping. Feels like setting down a sack of stone. Go on, then.
  [Pip whispers wide-eyed at his elbow: "Grandad — did you actually hear the god talking?!" Bastian winks once without moving his pipe.]
  [portrait: BASTIAN, smug] Every word, Pip. For thirty years. Don't tell Chancellor Hollis.
[else]
  [portrait: BASTIAN, sad] You carried Voss's beacon straight into my deep seams, child, and his enforcers followed it to my people. I'll keep my stone.

[Lock 14 — Spooky Plate · Warden Ysolde Ashgrave:]
[if CONSENT(YSOLDE)]
  [The whispering spirit-echoes across the stadium soften into golden warmth; if redeemed, Kestrel steps calmly beside Ysolde and lays his bare hand over hers on the pylon.]
  [portrait: YSOLDE, neutral] Go home. All of you. Go home.
[else]
  [portrait: YSOLDE, sad] Morwen asked me to keep one boy safe and I couldn't. I won't surrender the only place I can still hear them both.

[Lock 15 — Iron Plate · Warden Magnus Strade:]
[if CONSENT(MAGNUS)]
  [portrait: MAGNUS, neutral] Tolerances exceeded. Releasing the component.
  [A quiet beat; his prosthetic hand clicks shut cleanly.]
  [portrait: MAGNUS, happy] That was a joke. I am told I should make them.
[else]
  [portrait: MAGNUS, angry] I won't hand Cogsworth's future back to an absent god. Gods had three hundred years. Engineers had ten.
```

### **Bar 6 — Locks 16–18 (`Nyx · Celestine · Sigrun`)**
```
[Lock 16 — Dread Plate · Warden Nyx Calloway:]
[if CONSENT(NYX)]
  [portrait: NYX, neutral] My house kept one secret for three hundred years. I'm keeping none. Take the dark with you, sweetheart.
[else]
  [portrait: NYX, smug] Everything has a price, sweetheart, and you never paid mine. The dark stays where it's useful.

[Lock 17 — Pixie Plate · Warden Celestine Aubade:]
[if CONSENT(CELESTINE)]
  [Celestine lifts her chin and sings clearly into the blinding white wind — and across all eighteen stadium tiers, forty thousand citizens rise and sing the final verse with her!]
  [portrait: CELESTINE, happy] Not chained, not broken, not bought, not crowned — given back, as a gift is found.
[else]
  [portrait: CELESTINE, sad] I cannot lie, so hear it plainly: you're singing in the wrong key, and I will not give the dusk to that song.

[Lock 18 — Draco Plate · Warden Sigrun Ashfall:]
[if CONSENT(SIGRUN)]
  [portrait: SIGRUN, neutral] Dragons don't let anything through they haven't weighed. I've weighed this. It's too heavy for anyone. Go.
[else]
  [portrait: SIGRUN, angry] You swore over Ashkaar's fire that you'd keep the Plates. I believed you. So I'm keeping mine out of your reach.

Switch S159 CH21_FINALE_DONE = ON. V142 = 8.
```

---

## 8. Valen's Passing, Your Starter & Arceus's 18 Pokémon Memories (`V142 == 8 → 10`)
*(All main-route paths except Gilded Chain)*
```
[Lock 18 shatters into drifting white feathers of pure light! Silence falls over Crownhaven like snow. Inside the calm Concordance Ring, Sovereign Valen's crystal arm does not crack to glass — it warms, softens, and begins to rise as gentle golden motes.]
[if ILSA_RECONCILED]
  [Valen smiles softly without needing to turn his head, feeling his daughter's bare hands steady on his shoulder.]
  [portrait: VALEN, happy] ...Little owl. You heard me at last.
[He meets your eyes across the Ring — speaking your given name aloud for the first and only time in his life.]
[portrait: VALEN, happy] Thank you, \PN. Open the door.
[He dissolves peacefully into warm rising light. The empty Sovereign's Crown touches the limestone flags softly, rolls twice, and rests completely still.]
V142 = 9.

[Freed and radiant, ARCEUS descends to hover gently above the Concordance Ring — all eighteen Plates orbiting slow and whole around its golden wheel, save for one star-shaped hollow at the center of its chest.]
[Without a whisper of pain, the colorless Legend splinter lifts smoothly out beneath your collar, glides across the warm air to kiss the Crown's crystal, and snaps into place! The Legend Plate rings one whole, cloudless note!]
[SFX: Poké Ball click! Without waiting for your hand, YOUR foreign NULL Starter pops out into the blinding silence and steps straight up beside your knee — planting its paws square on the limestone directly facing God!]
[Kneeling quietly where Valen stood, Ilsa lets go of every Psychic shield she ever built — carrying Arceus's serene, resonant voice clearly to every single person across Crownhaven.]
[name: Arceus] Little light. You — and the small uncolored heart walking beside your boots — have carried me far.
[name: Arceus] Three centuries my fragments lay scattered across these hills. Kings called them power. Scholars called them law. None asked what grew beside them in the mud.
[name: Arceus] Yet I watched through eighteen eyes as you walked the eighteen roads —
[Eighteen brief, luminous ribbons of memory drift through the golden air around you and your Starter:]
[name: Arceus] — a small Riolu hearing peace inside your silence; a Muse singing off the written script; glowing Galvantula silk lighting a village cut from the grid;
[name: Arceus] — a stranded Wailmer calf splinted on Ebbmouth's flats while a Lapras sang through harbor fog; a faithful Yamper refusing to leave frozen shoes in a dark alley; living Unown spelling an old warning in desert dust;
[name: Arceus] — a Growlithe warming glass ankles beside a bruised Chansey holding a green shield over a sleeping child; a furnace Coalossal weeping beside its smith; a shy Ogre lowering her mask beneath the Bride Tree;
[name: Arceus] — a Mamoswine leaning into Lake Rime's thaw; a Corviknight beating through storm-walls; a quiet Hatterene lowering its brim at last;
[name: Arceus] — healing salt deep in Cragholm's rock; a blue Chandelure candle and a royal blade waiting for one honest hand; black lightning unchained inside a foundry;
[name: Arceus] — a stubborn Muk holding a stair in the dark; a lonely ghost sewing yellow cloth to be loved; and white fire bowing its head over cooling glass.
[Arceus inclines its radiant brow gently toward you and your Starter — both of you small, uncolored, standing tall before the creator of the world.]
[name: Arceus] They call these eighteen Plates my blessing. I have never once been asked.
[name: Arceus] Return my heart and the eighteen with it — or keep what was borrowed for another age.
[name: Arceus] I will not take what is not given. Speak, walker.
```

### **THE SPOKEN FINAL CHOICE (`CHOICE :ch21_final` — Authored PC Speech #4!)**
```
> "Go home. Take them with you." (return)                         [always]
  Script: pf_choose(:ch21_final, :return)
  \pf[PLAYER,neutral] Go home. Take them with you. Velmora can walk on its own feet now.
> "I'll keep them. I'll keep everyone safe." (keep)              [always]
  Script: pf_choose(:ch21_final, :keep)
  \pf[PLAYER,neutral] I'll keep them. I'll wear the Crown and keep everyone safe.
> (Hesitate.) (borrowed)                                          [BORROWED_OPEN]
  Script: pf_choose(:ch21_final, :borrowed)
  [if KESTREL_BEARS]
    [Kestrel steps smoothly past your shoulder, lifting Valen's empty Crown with steady hands.]
    [portrait: KESTREL, neutral] Not you, \PN. Let me be nearest — just this once.
  [else]
    [Sigrun steps smoothly past your shoulder, lifting Valen's empty Crown without flinching.]
    [portrait: SIGRUN, neutral] Not you, kid. I felt relieved once when I dodged this Crown. Never again.
> "Stay. Stay and power the world." (concord)                     [CONCORD_OPEN]
  Script: pf_choose(:ch21_final, :concord)
  \pf[PLAYER,neutral] Stay. Stay and power the world so nobody freezes again.
> "No. No more gods." (unmake)                                    [UNMAKE_OPEN]
  Script: pf_choose(:ch21_final, :unmake)
  \pf[PLAYER,angry] No. No more Plates, no more chains — no more gods!
```
- **Homecoming Boon (`CHOICE :ch21_boon`, on `:return` paths):** Before the Plates rise, the seven crowns kneel for your one binding Champion's Boon: **End all war reparations & lift any occupation (`BOON_LIFTS_OCCUPATION`)** / **Seat Nadir permanently on every council** / **Dissolve the Sovereign Seat forever**.
- `Script: Prismfall.trigger_ending` · `V142 = 10.`

---

## 9. Main Story Endings → **CHAMPION UNLOCKED: CAP `100`!**

### **CANON GOOD ENDING — *Homecoming* (`END_HOMECOMING`)**
*(Triggered by `:return` + Wardens' Consent `>= 12` + Harmony `>= +2` + no unlifted `WAR_OCCUPATION` + Kestrel alive!)*
1. **The Ascent & The Wakings (`ARC-1` Shot 7):**
   ```
   [Arceus rises smoothly into the sunlit clouds carrying all eighteen glowing Plates home as warm golden rain washes Crownhaven clean of every last violet mote of Bleed.]
   [Cut — Lowlight Alley, Lumen City: The crystal around twelve-year-old Dex melts into harmless dew! He blinks awake straight mid-sentence just as his ecstatic Yamper tackles him clean off his feet into a clattering tower of Fizzbolt cans while Rook cries laughing two steps away!]
   [name: Dex] —and THAT'S why my sister says I talk too fast! Wait — ROOK?! Why are you crying on my shirt?!
   [portrait: ROOK, crying] Shut up, kid — just hug your dog!

   [Cut — Verdance Bride Tree: Golden-red autumn leaves flutter downward for the very first time in three centuries! Aunt Elin opens her eyes slowly inside Rowan and Juno's arms — and atop Juno's curls, her Ever-Bloom wreath finally wilts peacefully into soft fragrant petals!]
   [portrait: JUNO, crying] Aunt Elin! Look up — it's autumn! It's finally autumn!
   [portrait: ROWAN, crying] ...Welcome back, Elin. You slept through a terribly long summer.

   [Cut — Mirefen Quiet Ward & Marrowgate: Forty crystallized sleepers draw warm waking breaths across Mirefen's ward! Gran Halley blinks down at her leaping Growlithe while nine-year-old Ama sits up rubbing clear, ordinary hair. Standing beside Wenlow's Chansey with his plague mask hanging loose in his fingers, Dr. Corvin Mott lets out one quiet, stunned laugh.]
   [portrait: CORVIN, happy] Well. Look at that — forty patients discharged at once, and zero of them have the good manners to pay their copay.
   [Cut — Marrowgate border arch: Kaito Ren and Mega Lucario lean their shoulders together against the rusted iron gate and swing it wide open into golden evening light as ten-year-Fixed silhouettes dissolve peacefully into warm wind.]
   [portrait: KAITO, sad] ...Gate's open. Rest easy now.

   [Cut — Crownhaven Prism Arena floor, late afternoon: Alone beside your Starter on the quiet limestone, a dropped Meridian handheld scanner chimes softly beside your shoe — printing a faint, warm, utterly ordinary tint across its screen. For the first time in your fifteen years, the plain, un-miracled earth of Velmora has imprinted on YOU.]
   ```
2. **One Year Later — *Festival of Seasons* (Fallmorn, AF 301):**
   ```
   [Cut — Briarwick / Lumen Road: Rook Calder & Tamsin Loom snip a hand-woven moth-silk ribbon outside their sunlit Loom & Sound Studio while Dex and Yamper cheer from their neighboring Fizzbolt stand!]
   [portrait: TAMSIN, happy] Open for business! Zero sponsors, zero debt!
   [portrait: ROOK, happy] And zero filters — come on in, Velmora!

   [Cut — Gravenmoor Cathedral: Warden Ysolde Ashgrave slides a brass key across the stone table toward Redeemed Kestrel while old Hesper Vane steps off the Antumbra ferry holding sea-thrift for Morwen's headstone.]
   [portrait: YSOLDE, happy] Ten years I kept her chair warm, Kestrel. Yours if you want it — damp walls included.
   [portrait: KESTREL, smug] Only if you let me fix the roof first.

   [Cut — Gloaming Hilltop at midnight: Barefoot in the grass, sixty-one-year-old Celestine Aubade tilts her silver-streaked head up to drink in her very first real star-filled night sky.]
   [portrait: CELESTINE, happy] Oh... they're even brighter than the old songs claimed. And I cannot lie.

   [Cut — Verdance Autumn Orchard (Weak Spot #8 — Nell's Closing Beat): Beneath orange-gold apple boughs, JUNO holds a fresh wooden orchard slate steady while NELL — a head taller, white chalk smudged across both cheeks — finishes lettering "SEASON ONE" with fierce concentration.]
   [name: Nell] Told you I had the neatest S in Ironreach. Now it's the neatest S in Verdance too!
   [portrait: JUNO, happy] Best S in Velmora, Nell. Come on — Aunt Elin's cider's getting cold and Sweetpea already stole a tart!

   [Cut — Cragholm hearth: Old Bastian Ore closes his eyes peacefully in his favorite miner's chair with Pip holding his calloused hand — "with nothing in his keeping."]
   [Cut — Pilgrim's Rest mailbox: Corvin's crisp parchment invoice — "Item: one (1) world, saved. Paid in full. Total: ₽0. P.S. Taking Sunday off."]
   [Cut — Basilica Roof (if PC_SPARED_VOSS): Aurelian Voss watches a plain morning sunrise beside Professor Larch with two steaming mugs.]
   ```
   - **Comedy Epilogue — `"Lecture Forty"` (`15_COMEDY.md` §4):**
     ```
     [portrait: LARCH, neutral] Lecture forty. You fought God.
     [portrait: LARCH, angry] [emote: anger] I had it WRITTEN DOWN! Right under "lick a Lattice"!
     [portrait: LARCH, crying] Your mother asked me for one thing—
     > You kept me.
     [portrait: LARCH, crying] ...Drink your tea.
     [You finally take a full, unblinking sip of Larch's bitter kelp tea.]
     > It's disgusting.
     [portrait: LARCH, happy] I know.
     ```
   - **Final Scene — Ferrow's Landing Ferry Rail:**
     ```
     [Hallow Strait gleams open blue — quarantine buoys dragged ashore, white sails crossing freely once more! Leaning over the Dovetail's salt-worn timber rail beside your foreign Starter, you hear heavy boots thump warmly behind you.]
     [portrait: EDDA, happy] Don't lean on my rail like that, sprog — you'll scuff the fresh paint!
     [name: Edda] Welcome home to plain weather, Champion.
     ```
   - **★ `END_GOLDEN_DAWN` (*Golden Dawn — True Best Ending* · Fair Narrative-Devotion Lock: `:ch21_final == :return` + `CONSENT >= 12` + `Resonance >= 2` + no unlifted `WAR_OCCUPATION` + Kestrel Redeemed [`!KESTREL_LOST`, `Bond >= 8`] + `ILSA_RECONCILED`):**
     ```
     [Everything in Homecoming, PLUS: Kestrel stands bare-handed beside you and Juno at the 18-Plate Chord from Turn 1; Morwen Vane's cleared name rings across the Wayfarer Sanctuary bell at dawn; and the final golden epilogue shot frames all three childhood friends — you, Juno, and Kestrel, with your Starter, Tsareena, and Aegislash beside you — leaning together on Ferrow's pier watching the Dovetail sail into an un-quarantined Velmora!]
     [portrait: JUNO, happy] Look — the fog's completely gone! Come on, you two, Professor Larch is saving us breakfast!
     [portrait: KESTREL, happy] Race you to Tidewatch, \PN. Fair fight this time — I promise.
     [Note: If the player also cleared the hidden Day-0 Basilica Crypts Gauntlet (S971), Kestrel flashes a quiet grin at your hip's sole Life Orb — unlocking the Post-Game Secret Dawn Spar epilogue!]
     ```

### **Earned Alternate Endings (`10_CHOICES_ENDINGS.md` §5)**
```
[END_UNFINISHED — "Homecoming, Unfinished" (:return with Consent < 12 OR Harmony < +2 OR unlifted WAR_OCCUPATION):]
[Plays each refusing city's Last Shatter epilogue slide verbatim from story/11_FINALE_LINES.md §3 — bitter scars, free tomorrow.]

[END_EMPTY_LIGHTHOUSE — "The Empty Lighthouse" (:return with KESTREL_LOST):]
[Ferrow's Lighthouse lamp burns bright into an empty dusk sky. You hold Kestrel's sheathed Aegislash beside Hesper Vane.]
[portrait: HESPER, sad] Nobody out on the strait needs the lamp anymore, sprog. I still trim it every evening.

[END_LONG_VIGIL — "The Long Vigil" (:keep):]
[Ten years later in Crownhaven's Sanctum. You sit quietly beside Juno and Kestrel; beneath your left cuff blooms the first pale fleck of prismatic crystal.]
[portrait: JUNO, sad] ...You promised you'd tell us the day it started.

[END_BORROWED_CROWN — "The Borrowed Crown" (:borrowed):]
[From the Dovetail's departing rail you watch Crownhaven shrink into mist while Kestrel or Sigrun stands alone on the parapet hiding one gloved hand.]

[END_CONCORD_DAWN — "Concord Dawn" (:concord or :ch21_hand == :take):]
[Crownhaven hums in steady amber prosperity beneath a half-bound god. Celestine closes the curtain in hushed fairy-tale cadence:]
[portrait: CELESTINE, sad] Once upon a time, a god was kept in a golden box. It was warm. It was quiet. For a while.

[END_HOLLOW_SPRING — "The Hollow Spring" (:unmake):]
[Eighteen Plates shatter in one violent night of fire and falling glass; Velmora wakes broken, bruised, and forever un-owned.]

[END_GILDED_CHAIN — "The Gilded Chain" (Canon Bad Ending — un-sabotaged Arbiter Engine holds):]
[Inside the humming Prism Arena floats "the Sovereign Who Sleeps" keeping eighteen cities blazing gold. High above the skyline sits Aurelian Voss's chipped linesman mug, steaming gently.]
[portrait: VOSS, sad] Rest easy, \PN. The lights will never go out again.
[No Post-Game.]
```

```
CREDITS ROLL!
[if ending != :END_GILDED_CHAIN]
  SYSTEM: CHAMPION STATUS ACHIEVED — PLAYER LEVEL CAP RAISED TO 100!
  Switch S160 POSTGAME = ON.
  → Continues directly in story/41_SCRIPT_POSTGAME.md ("Fallmorn — Cap 100 Post-Game")!
```
