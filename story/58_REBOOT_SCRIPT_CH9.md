# Reboot Script — Chapter 9: "The Siege of Verdance" (The Root Road → Verdance)

> **Canonical Lock:** Story Reboot Rev 2.1 (`PROPOSAL.md` §6, §12.1–12.2, §12.8).
> **Chapter State:** `V101 STORY_ACT = 3`, `V102 STORY_CHAPTER = 9`, `V158 RB_CH9_STEP`, `Cap = 59` (Juno · Gym 9 · Grass).
> **Choice Key:** `:ch9_siege` (`:vault` = Meadow Plate SAVED, Verdance gates damaged / `:gates` = city spared, Meadow Plate LOST to Hollis).
> **Note:** Per §12.2, the **Insect Plate** (Briarwick) is confiscated off-screen under Crownhaven's Emergency Containment Mandate at the start of Act III (`Plates Lost` advances by 1).
> **Exact Built Route:** `692` Tailings → `680` Rootdeep → `681` Prism Falls → `693` Briarway → `280` Verdance → `293` Verdance Gym.

---

## Map 680 — The Rootdeep (North Trail `[32..35, 0]` · Ancient Vault Clearing `[34, 24]`)

### EV "RB Mandate Proclamation & Arcade Rotom Call" (Autorun on arrival · `RB_CH9_STEP == 0` → `1` · Scene 9.1)
```
(SE: Phone, Cries/ROTOM — Your Pokégear buzzes with a crackling neon jingle; Rook's Arcade Rotom hijacks the mic!)
[portrait: ROOK, panic]
[name: Rook] Hey—get off the mic, little gremlin! \PN, can you hear me through the static?!
[portrait: ROOK, serious]
[name: Rook] Keep moving—don't stop to catch your breath! Orin just rammed an Emergency Mandate through the Council!
[portrait: ROOK, angry]
[name: Rook] Called a dawn quorum while half the outer delegates were still on the sleepers. Didn't even let them vote!
[name: Rook] Directorate troops walked straight into Briarwick at sunrise and crated up Tamsin's Insect Plate.
[portrait: ROOK, sad]
[name: Rook] Didn't even break a lock—just handed Tamsin a stamped receipt and called it protective custody.
[portrait: ROOK, serious]
[name: Rook] Worse: Commander Hollis is already crossing the Root Road into Verdance for the Meadow Plate!
[name: Rook] And get this—Roman's riding flank on his east column. I don't think he's there for the scenery.
[portrait: ROOK, happy]
[name: Rook] Oh—before my Arcade buddy hijacks the speaker again, I beamed the Rotom Catalog over your signal!
[name: Rook] That third plasma gremlin from Lumen kept pinging your Pokédex. Figure you need the backup more than my tills!
(RECEIVE KEY ITEM: `:ROTOMCATALOG`.)
[portrait: ROOK, serious]
[name: Rook] Give Hollis hell for me, \PN. And tell Juno Lumen's keeping a lantern lit for Verdance.
[portrait: TESSA, angry]
[name: Tessa] Tamsin didn't even get a warning... Orin's done pretending the Festival Council is a partnership.
[portrait: TESSA, serious]
[name: Tessa] Juno just stepped into Verdance's mantle, and Hollis is already on her bridge. No detours—let's run!
(SET `RB_CH9_STEP = 1`.)
```

---

## Map 280 — Verdance - Market Terraces (Bridge Warden `[46, 48]` · Gate Serjeant `[73, 11]` · Cathedral `[16, 25]`)

### EV "RB Two-Front Siege Choice" (Touch `[44..47, 50]` · `RB_CH9_STEP == 1` → `2` · Scene 9.2 · Action & Consequence)
```
(Verdance's bells clang across the terraces. Juno plants her boots squarely on the central bridge facing Commander Hollis and Roman.)
[portrait: JUNO, angry]
[name: Juno] Not one step further across this bridge, Hollis! Verdance doesn't sign its roots over to a clipboard!
[portrait: HOLLIS, neutral]
[name: Commander Hollis] Lower your voice, Warden Hale. Mandate Four is already sealed by the Festival Council.
[portrait: HOLLIS, deadpan]
[name: Commander Hollis] My vanguard is at your east gates, and my breach team is heading for the Rootdeep. Choose wisely.
[portrait: ROMAN, smug]
[name: Roman] Aw, look—our rising star arrived right on cue. Tough spot, \PN: save the stone or save the people?
[portrait: JUNO, panic]
[name: Juno] \PN! Hollis split his column on purpose—he's pushing into the Rootdeep vault for our Meadow Plate!
[portrait: JUNO, angry]
[name: Juno] And Roman's leading the Directorate vanguard straight against the east Market Gates!
[portrait: JUNO, serious]
[name: Juno] I can hold one front with Tsareena, you hold the other. Call your line—and don't look back!

> Hold the Rootdeep Vault against Hollis (`:vault` · Meadow Plate SAVED · Verdance gates take damage)
> Hold the Market Gates against Roman (`:gates` · Verdance spared · Hollis takes the Meadow Plate)

--- IF :vault ---
[portrait: JUNO, serious]
[name: Juno] Then the Market Gates are mine! Hold the roots, \PN—don't let him set one boot on that stone!
[portrait: ROMAN, smug]
[name: Roman] Oh good—I get the Warden herself. Try to keep up with the stonework, Juno.
[portrait: HOLLIS, neutral]
[name: Commander Hollis] Clean triage, \PN. You went straight for the strategic heart instead of the loud distraction.
[portrait: HOLLIS, serious]
[name: Commander Hollis] Under Emergency Mandate Four, the Meadow Plate transfers to Crownhaven custody. Step aside.
[name: Commander Hollis] I have no quarrel with you. I served beside Wardens before you owned a pair of road boots.
[portrait: HOLLIS, deadpan]
[name: Commander Hollis] ...Very well. Let us see what eight badges look like against a standing column.

BATTLE: [:COMMANDER_HOLLIS, "Hollis", 1] — Field: :MEADOW · 6 mons at Lv 57–60 (canLose = false)

[portrait: HOLLIS, deadpan]
[name: Commander Hollis] Impressive discipline. Four minutes past schedule, and your line still hasn't buckled.
[portrait: HOLLIS, neutral]
[name: Commander Hollis] Mandate units—withdraw from the vault. We do not spend good soldiers on a stalemate.
[name: Commander Hollis] Hold your ground well, \PN. Shame you are defending a house whose foundations are already sinking.
(Hollis salutes crisply and withdraws. Juno arrives soot-streaked from the east gate.)
[portrait: JUNO, sad]
[name: Juno] Hah... you actually pushed him back! Sorry—I'm covered in gate soot.
[portrait: JUNO, angry]
[name: Juno] Roman's squad chewed up the old cedar arches at the east gate, and the bakers are ready to riot...
[portrait: JUNO, happy]
[name: Juno] ...but the Meadow Plate is STILL rooted in Verdance's earth! You held the vault, \PN!
[portrait: JUNO, serious]
[name: Juno] No tears, no favours. I'm Verdance's Warden now—meet me inside Verdance Gym and earn Badge Nine cleanly!

--- IF :gates ---
[portrait: JUNO, serious]
[name: Juno] Keep Roman off the market stalls, \PN! I'm diving south to the Rootdeep—he's NOT getting our Plate!
[portrait: HOLLIS, neutral]
[name: Commander Hollis] Predictable. Proceed to the Rootdeep vault—maintain formation.
[portrait: ROMAN, smug]
[name: Roman] Look who sprinted straight for the crowd over the stone. Eight badges and you still can't help yourself.
[portrait: ROMAN, deadpan]
[name: Roman] Relax—I'm not wearing Orin's badge. I just wanted a front-row seat to see if you grew teeth since Duneholt.
[portrait: ROMAN, serious]
[name: Roman] You want to play hero for the fruit stalls, \PN? Fine. Show me you're more than speeches!

BATTLE: [:RIVAL_ROMAN, "Roman", 2] — Field: :CITY · 6 mons at Lv 58–60 (canLose = false)

[portrait: ROMAN, shocked]
[name: Roman] ...Tch. Alright—that switch-in was actually sharp.
[portrait: ROMAN, angry]
[name: Roman] Fine, fine—the gate's yours! Vanguard, fall back—nobody's touching their precious lanterns.
[portrait: ROMAN, smug]
[name: Roman] Catch your breath and listen toward the Rootdeep, hero. Hollis doesn't miss appointments.
(Roman withdraws as a distant cargo horn sounds from the Rootdeep canopy.)
[portrait: JUNO, sad]
[name: Juno] \PN... not a single townsfolk took a scratch at the gates. Every stall on the terrace is standing.
[portrait: JUNO, angry]
[name: Juno] I threw everything Tsareena had at his flank—and Hollis still walked clean past me to the Meadow Plate.
[portrait: JUNO, serious]
[name: Juno] It burns, \PN. It really burns. But Verdance didn't fold today, and neither am I.
[name: Juno] I'm Verdance's Warden now—not the nervous kid from Saltmere. Meet me inside Verdance Gym for Badge Nine!
--- END ---

(SET `RB_CH9_STEP = 2`. Verdance Gym 9 opens.)
```

---

## Map 293 — Verdance Gym (Gym 9 · Grass · Cap 59 · Warden Juno)
```
(Live Gym 9 battle stands: Whimsicott 57, Florges 57, Lilligant 58, Shiinotic 59, Roserade 59, Tsareena 61; TM53 Energy Ball + Badge 9.)
[portrait: JUNO, happy]
[name: Juno] You fought like the wind through the canopy! Take Badge Nine—you've outgrown every lesson I ever gave you!
[portrait: JUNO, serious]
[name: Juno] Word from the north: Hollis's columns are already massing on Whalebone Road outside Rimeholt.
[name: Juno] Take the Hart Road (`700 → 701 → 712`) north—Anja and Mila are going to need you!
(SET `RB_CH9_STEP = 3`, `V102 STORY_CHAPTER = 10`.)
```
