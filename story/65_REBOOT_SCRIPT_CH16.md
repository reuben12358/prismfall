# Reboot Script — Chapter 16 (Act IV Climax): "Drowned Sanctuary" (Underveil → Vex's Final Stand / Ruin Ambush)

> **Canonical Lock:** Story Reboot Rev 2.1 (`PROPOSAL.md` §7, §12.2, §12.6–12.8).
> **Chapter State:** `V101 STORY_ACT = 4`, `V102 STORY_CHAPTER = 16`, `V165 RB_CH16_STEP`, `Cap = 85` (Nyx · Gym 16 · Dark Doubles).
> **Critical Check at End of Ch 16:** **Plates Lost Ledger (`§12.2`)** — if **8 or more Plates lost** on Canon path → **Earned Game Over #1: Premature Crucible Ignition (`:GO_RB_CRUCIBLE_EARLY`)!** (Does NOT apply on Ruin Route.)
> **Mega Ring Beat:** After Badge 16, Brann forges your **Mega Ring** (`AS_FORGE_REMEMBERS` → `:MEGARING`)!
> **Exact Built Route:** `832` Brink → `820` Hanging Stair → `821` Drownings → `420` Underveil → `429` Drowned Cathedral of Aurel → `433` Underveil Gym.

---

## Map 420 — Underveil - Lantern Tiers (Nyx's Hall `[21, 16]` · Drowned Cathedral `[64, 16]` · Gym `[44, 16]`)

### EV "RB Maren's Welcome & Nyx's Shelter" (Touch `[20..23, 18]` · `RB_CH16_STEP == 0` → `1` · Scene 16.1)
```
--- IF CANON (`:ch12_ruin_ponr != :ruin`) ---
(Bioluminescent lanterns shimmer over flooded stone arches where Maren waits beside Warden Nyx.)
(Before anyone can trade greetings, two puffed-up Directorate ledger-enforcers swagger onto the landing!)
[name: Ledger Enforcer] Halt! By Emergency Mandate Section Twelve, Underveil's shadow-markets and lanterns are hereby impounded!
[name: Junior Auditor] Step aside, locals! We have *triple-stamped* Directorate ink and a very strict timetable!

--- IF `pf_chose?(:ch15_roman_deal, :clean)` (Deadpan Joint Slay — Nyx & Roman) ---
(Nyx and Roman—leaning against opposite lantern-pillars—share one slow, deeply unbothered glance.)
[portrait: NYX, deadpan]
[name: Nyx] Triple-stamped. How terrifying. Tell me, darling—did Crownhaven forget to mention your wax seal is upside down?
[portrait: ROMAN, deadpan]
[name: Roman] And signed by a clerk who transferred to Ossaria three weeks ago. Also, you're both standing on a trapdoor.
[name: Ledger Enforcer] W-what?! That warrant was verified by—wait, what trapdoor—?!
(SE: Switch)
[portrait: NYX, smug]
[name: Nyx] The one over the brackish canal, sweetheart. Though if you prefer the stairs, they're right behind your ego.
[portrait: ROMAN, smug]
[name: Roman] I'll count to three. One. Two—
(SE: Door exit)
[name: Junior Auditor] RETREAT! THE STATUTE DOESN'T COVER CANALS! BACK TO THE LIFT!
[portrait: NYX, happy]
[name: Nyx] Honestly, Roman, we should charge admission. Shame you didn't visit Nadir sooner.
[portrait: ROMAN, deadpan]
[name: Roman] Don't get sentimental, Nyx. Your canal smells terrible.

--- ELSE (`:backs_orin` — Deadpan Joint Slay — Nyx & Tessa) ---
(Nyx and Tessa—leaning against opposite lantern-pillars—share one slow, deeply unbothered glance.)
[portrait: NYX, deadpan]
[name: Nyx] Triple-stamped. How terrifying. Tell me, darling—did Crownhaven forget to mention your wax seal is upside down?
[portrait: TESSA, deadpan]
[name: Tessa] And Section Twelve expired Tuesday. That's a Mirefen dock-stamp, not a warrant—I photographed the real one.
[name: Ledger Enforcer] W-what?! Impossible—who even are you two—?!
(SE: Switch)
[portrait: NYX, smug]
[name: Nyx] The Warden whose trapdoor you're standing on, sweetheart. And the girl holding the receipts.
[portrait: TESSA, smug]
[name: Tessa] The brackish canal's twenty feet straight down, by the way. Lovely swim this time of night.
(SE: Door exit)
[name: Junior Auditor] RETREAT! THE STATUTE DOESN'T COVER CANALS! BACK TO THE LIFT!
[portrait: NYX, happy]
[name: Nyx] Honestly, Tessa, we should charge admission. Crisp footwork with that counterfeit stamp.
[portrait: TESSA, neutral]
[name: Tessa] Wasn't even hard. Orin's auditors never read their own footnotes.
--- END JOINT SLAY ---

--- IF `pf_chose?(:ch6_mirefen_strike, :strike)` OR `pf_chose?(:ch6_mirefen_strike, :third_road)` ---
[portrait: MAREN, happy]
[name: Maren] Hah! Look who dropped down the Hanging Stair! Welcome to Nadir's safe-house, \PN.
[name: Maren] You stood by Mirefen when it counted—beds, hot soup, and dry boots are on the house!
--- ELSE (`:convoy`) ---
[portrait: MAREN, angry]
[name: Maren] Only reason I'm letting a Crownhaven lapdog past my lanterns is Nyx vouched for you.
[name: Maren] Mirefen remembers who signed our lifts over to Zenith. Keep your hands where I can see 'em.
--- END ---
[portrait: NYX, neutral]
[name: Nyx] Save the nostalgia for after midnight, darling—we have an actual pest problem at the Drowned Cathedral.
[portrait: NYX, angry]
[name: Nyx] Vex severed ties with Orin's Directorate an hour ago. Turns out even rats can smell a sinking airship.
[portrait: NYX, serious]
[name: Nyx] He's cracking our sunken vault for the Dread Plate to buy his own passage across the outer sea.
[name: Nyx] Head east to the Drowned Cathedral, \PN. I'll lock the south arch—let's end his little tour tonight.
(SET `RB_CH16_STEP = 1`. Drowned Cathedral `429` unlocks.)

--- IF RUIN ROUTE (`:ch12_ruin_ponr == :ruin`) ---
(Lantern-light ripples across the flooded steps. Four silhouettes block the arch shoulder-to-shoulder: **REID, TESSA, MILA, and ROMAN**—with Roman stepping cleanly in front of the other three!)
[portrait: ROMAN, serious]
[name: Roman] Hold the line behind me, all three of you. If \PN wants the Dread Plate, they're carving through us first.
[portrait: REID, sad]
[name: Reid] \PN... please. One last time—stop before there's nothing left of who we were on that ferry!
[portrait: TESSA, angry]
[name: Tessa] Save your breath, Reid! Look at their eyes—they stopped listening back in Lucent!
[portrait: MILA, serious]
[name: Mila] No more splitting up. Together, then—just like we should've stood from the start!

BATTLE 1 (Ruin Gauntlet): Double [:RIVAL_ROMAN, "Roman", 5] + [:RIVAL_TESSA, "Tessa", 3] — Field: :NEW_MOON · Lv 84–87 (canLose = false)
[portrait: REID, angry]
[name: Reid] Roman—Tessa! Hold on—Mila and I aren't letting them past this arch!
BATTLE 2 (Ruin Gauntlet): Double [:RIVAL_REID, "Reid", 4] + [:RIVAL_MILA, "Mila", 2] — Field: :NEW_MOON · Lv 84–87 (canLose = false)

[portrait: ROMAN, angry]
[name: Roman] ...Get up, Reid... get back to Crownhaven... warn Harlan and Orin...
(Silence settles over the flooded lantern tiers as you step past all four fallen rivals. Inside the empty Drowned Cathedral, you lift the Dread Plate straight from its sunken cradle.)
--- END ---
```

---

## Map 429 — Drowned Cathedral of Aurel (Canon Climax · Exit `[16..18, 31]` · Altar `[17, 14]` · Scene 16.2)

### EV "RB Vex's Rogue Final Stand" (Touch `[15..18, 16]` · `RB_CH16_STEP == 1` → `2`)
```
(Vex crouches atop the sunken altar beside a sputtering siphon box, wild-eyed as black water laps the steps.)
(Behind you, Warden Nyx swings the iron south-arch gate shut with one gloved hand.)
[portrait: VEX, angry]
[name: Vex] Stay back, both of you! I know how Orin's math works—there's no chair at his table for a street fixer!
[portrait: VEX, smug]
[name: Vex] Once that Crucible fires, guys like me get swept under the rug. One Dread Plate buys me a boat off this continent!
[portrait: NYX, deadpan]
[name: Nyx] You spent four whole acts slithering through everybody else's basements, Vex. Funny how they all end in mine.
[portrait: NYX, serious]
[name: Nyx] You ran out of tunnels—and out of buyers. Take him down, \PN.

BATTLE: [:FIXER_VEX, "Vex", 5] — Field: :NEW_MOON · 6 mons at Lv 84–87 (Liepard 84, Krookodile 85, Ariados 85, Drapion 86, Honchkrow 86, Obstagoon 87; canLose = false)

[portrait: VEX, panic]
[name: Vex] No—no, my whole squad's out! Hey, wait—easy! Don't throw me in Nyx's lockup, I'll talk!
[portrait: NYX, smug]
[name: Nyx] Dry cell, cold porridge, zero windows—consider it a lovely sabbatical until the Equinox passes.
[portrait: NYX, happy]
[name: Nyx] Maren, collect the trash. Velmora's done tripping over Vex's errands.
(Vex is off the board for good. Beneath the dark water, the Dread Plate rests safely in Underveil.)
[portrait: NYX, happy]
[name: Nyx] Clean finish, \PN. Step into Underveil Gym for Badge Sixteen—fair warning, I fight Doubles and never play nice.
[portrait: NYX, neutral]
[name: Nyx] Oh—and Warden Brann hauled half an anvil down the Hanging Stair just to wait by my doors for you.
(SET `RB_CH16_STEP = 2`. Underveil Gym 16 opens.)
```

---

## Map 433 — Underveil Gym (Gym 16 · Dark Doubles · Cap 85 · Warden Nyx) & Act IV Ledger Check
```
(Live Gym 16 Doubles battle stands: Grimmsnarl 84, Weavile 85, Absol 85, Umbreon 86, Zoroark 86, Honchkrow 88; TM79 Dark Pulse + Badge 16.)

### EV "RB Brann (Underveil Gym)" (`RB_CH16_STEP == 3` → `4`)
(Warden Brann waits beside the Gym doors, turning a small, soot-warmed iron box in his scarred hands.)
[portrait: BRANN, happy]
[name: Brann] Sixteen badges' worth of soot, frost, and bruised knuckles. Told you in Cindervault good steel doesn't crack—it tempers.
(He clicks the latch open. Inside rests a hand-beaten band of dark hearth-iron set with a luminous Key Stone.)
[portrait: BRANN, neutral]
[name: Brann] Stayed up three nights over my own hearth-fire beating that band flat—couldn't let some Crownhaven jeweler touch it.
[portrait: BRANN, happy]
[name: Brann] Folded a sliver of Cindervault iron right into the rim, so you never forget which towns stood at your back.
[portrait: BRANN, serious]
[name: Brann] Hold out your wrist, \PN. A Warden doesn't forge a Mega Ring for just any challenger. You earned every hammer-strike.
(Brann completes `AS_FORGE_REMEMBERS` → awards your **Mega Ring** `:MEGARING`!)
[portrait: BRANN, serious]
[name: Brann] Crownhaven's clock is running thin. Use that bond well—Act Five won't wait for anyone to catch their breath.

--- END OF ACT IV CHECK (CANON ONLY · §12.2 PLATES LEDGER) ---
--- IF `Prismfall::Tallies.ignition?` (8+ Plates lost) ---
(Every lantern along Underveil's stone ceiling flickers dead at once.)
(SE: Anim/HyperBeam)
(Through the high cavern fissures, a blinding pillar of white-gold energy tears skyward above Crownhaven!)
(Eight stolen Plates lock into place inside Orin's Crucible ahead of schedule—igniting before you ever reach Gloaming.)
[portrait: BRANN, shocked]
[name: Brann] ...No. Too many Plates slipped through our hands. The Crucible's already firing—we ran out of time!
(EARNED GAME OVER #1: `Prismfall.game_over(:GO_RB_CRUCIBLE_EARLY)` — Premature Crucible Ignition ending card + return to pre-choice checkpoint!)
--- ELSE ---
(Far above the cliffs, Crownhaven's skyline stays dark—enough Plates held beyond Orin's reach to keep the Crucible cold.)
[portrait: BRANN, happy]
[name: Brann] The Blind Road north to Gloaming is open, \PN. Go finish it—every forge in Velmora's burning for you.
(SHOW ACT IV END CARD: `pfm_card(:PF_RB_ACT4_END, "END OF ACT IV", "The Mirror Underground & The Crucible")`.)
(SET `RB_CH16_STEP = 4`, `V101 STORY_ACT = 5`, `V102 STORY_CHAPTER = 17`. The Blind Road `852 → 840 Blindwater → 841 Gloamwood Verge → 440 Gloaming` opens!)
--- END ---
```

---

## Chapter 16 Sidequests & Octave #7
- **Travelling Octave #7 (Umbreon Specialist · Map `420` Underveil Arch `[28, 30]` · `trainer_OCTAVE_SINGER`):** Moonlit undercity duel (`Umbreon 84`, `:NEW_MOON`); awards `:MOONSTONE` directly if Octave #6 already paid out, else banks it via `Prismfall::Reboot.octave_bank(7, :MOONSTONE)`!
- **Dockside Poaching Ring Finale (`Map 420` Sunken Dock):** Frees Vex's final caged rare variants (`TM97 Dark Pulse` / `Choice Band`).
- **Open-Mat Dojo (`Cap 85` Catch-Up Mentor · Underveil):** Preps your Mega-enabled team for Act V!
