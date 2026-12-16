# Reboot Script — Chapter 16 (Act IV Climax): "Drowned Sanctuary" (Underveil → Vex's Final Stand / Ruin Ambush)

> **Canonical Lock:** Story Reboot Rev 2.1 (`PROPOSAL.md` §7, §12.2, §12.6–12.8).
> **Chapter State:** `V101 STORY_ACT = 4`, `V102 STORY_CHAPTER = 16`, `V165 RB_CH16_STEP`, `Cap = 85` (Nyx · Gym 16 · Dark Doubles).
> **Critical Check at End of Ch 16:** **Plates Lost Ledger (`§12.2`)** — if **8 or more Plates lost** on Canon path → **Earned Game Over #1: Premature Crucible Ignition!** (Does NOT apply on Ruin Route.)
> **Mega Ring Beat:** After Vex falls (or Ruin ambush clears), Brann forges your **Mega Ring** (`AS_FORGE_REMEMBERS` at 15 badges)!
> **Exact Built Route:** `832` Brink → `820` Hanging Stair → `821` Drownings → `420` Underveil → `429` Drowned Cathedral of Aurel → `433` Underveil Gym.

---

## Map 420 — Underveil - Lantern Tiers (Nyx's Hall `[21, 16]` · Drowned Cathedral `[64, 16]` · Gym `[44, 16]`)

### EV "RB Maren's Welcome & Nyx's Shelter" (Touch `[20..23, 18]` · `RB_CH16_STEP == 0` → `1` · Scene 16.1)
```
--- IF CANON (`:ch12_ruin_ponr != :ruin`) ---
(Maren stands beneath the bioluminescent lantern-tier archway alongside Warden Nyx.)
--- IF `pf_chose?(:ch6_mirefen_strike, :strike)` OR `pf_chose?(:ch6_mirefen_strike, :third_road)` ---
[portrait: MAREN, happy]
[name: Maren] Look who dropped down the Hanging Stair! Welcome to Nadir's safe-house, \PN—beds and supplies are on the house!
--- ELSE (`:convoy`) ---
[portrait: MAREN, angry]
[name: Maren] Only reason I'm letting a Crownhaven lapdog past my lanterns is Nyx vouched for you. Don't push it.
--- END ---
[portrait: NYX, serious]
[name: Nyx] Save the history lesson—we've got a live break-in at the Drowned Cathedral (`429`, `[64, 16]`)!
[portrait: NYX, angry]
[name: Nyx] Vex cut ties with Orin's Directorate an hour ago. He's raiding our Dread Plate to buy his own way out of Velmora!
(SET `RB_CH16_STEP = 1`. Drowned Cathedral `429` unlocks.)

--- IF RUIN ROUTE (`:ch12_ruin_ponr == :ruin`) ---
(The flooded stone steps before `[44, 16]` are lit by four opposing silhouettes standing shoulder-to-shoulder: **REID, TESSA, MILA, and ROMAN**—with Roman stepping cleanly in front of the other three!)
[portrait: ROMAN, serious]
[name: Roman] Hold the line behind me, all three of you. If \PN wants the Dread Plate, they're carving through us first.
[portrait: REID, sad]
[name: Reid] \PN... please. One last time—stop before there's nothing left of us to save!
[portrait: TESSA, angry]
[name: Tessa] Save your breath, Reid! Look at their eyes—they aren't listening anymore!
[portrait: MILA, serious]
[name: Mila] Together, then. Just like we should've fought from the start!

BATTLE 1 (Ruin Gauntlet): Double [:RIVAL_ROMAN, "Roman", 5] + [:RIVAL_TESSA, "Tessa", 3] — Lv 84–87 (canLose = false)
BATTLE 2 (Ruin Gauntlet): Double [:RIVAL_REID, "Reid", 4] + [:RIVAL_MILA, "Mila", 2] — Lv 84–87 (canLose = false)

[portrait: ROMAN, angry]
[name: Roman] ...Get back to Crownhaven... warn Harlan and Orin...
(You walk past all four fallen rivals into the Drowned Cathedral `429` and claim the Dread Plate!)
--- END ---
```

---

## Map 429 — Drowned Cathedral of Aurel (Canon Climax · Exit `[16..18, 31]` · Altar `[15, 13]` · Scene 16.2)

### EV "RB Vex's Rogue Final Stand" (Touch `[14..18, 16]` · `RB_CH16_STEP == 1` → `2`)
```
(Vex stands atop the sunken altar beside a cracked siphon box, wild-eyed and cornered as Nyx closes the south arch behind you.)
[portrait: VEX, angry]
[name: Vex] Stay back, both of you! Orin's Crucible doesn't have a seat for a street fixer once the Plates are locked!
[portrait: VEX, smug]
[name: Vex] One Dread Plate buys me passage across the outer sea—and neither of you is taking it off me!
[portrait: NYX, serious]
[name: Nyx] You ran out of tunnels, Vex. Take him down, \PN!

BATTLE: [:FIXER_VEX, "Vex", 5] — Field: :CORROSIVE_MIRE / :NEW_MOON · 6 mons at Lv 84–87 (Liepard 84, Krookodile 85, Ariados 85, Drapion 86, Honchkrow 86, Obstagoon 87; canLose = false)

[portrait: VEX, panic]
[name: Vex] No—no, my team's down! Hey, easy—don't drop me in Nyx's lockup!
[portrait: NYX, happy]
[name: Nyx] You're done running Vex's errands across Velmora. Maren—lock him in the dry cell till the Festival's over.
(Vex is permanently removed from the board! The Dread Plate stays SAFE in Underveil!)
[portrait: NYX, happy]
[name: Nyx] Clean finish, \PN. Step into Underveil Gym (`433`) for Badge Sixteen—and Warden Brann's waiting outside with forged steel for your wrist!
(SET `RB_CH16_STEP = 2`. Underveil Gym 16 opens.)
```

---

## Map 433 — Underveil Gym (Gym 16 · Dark Doubles · Cap 85 · Warden Nyx) & Act IV Ledger Check
```
(Live Gym 16 Doubles battle stands: Grimmsnarl 84, Weavile 85, Absol 85, Umbreon 86, Zoroark 86, Honchkrow 88; TM79 Dark Pulse + Badge 16.)
(Brann completes `AS_FORGE_REMEMBERS` → awards your **Mega Ring**!)

--- END OF ACT IV CHECK (CANON ONLY · §12.2 PLATES LEDGER) ---
--- IF `Prismfall::Reboot.plates_lost >= 8` ---
(EARNED GAME OVER #1 — PREMATURE CRUCIBLE IGNITION!)
(A blinding pillar of white-gold energy tears skyward from Crownhaven on the distant horizon—the Crucible fires early with 8+ Plates before you ever reach Gloaming!)
(Displays Premature Crucible Ignition ending card + returns safely to pre-choice checkpoint!)
--- ELSE ---
(SHOW ACT IV END CARD: `pfm_card(:PF_RB_ACT4_END, "END OF ACT IV", "The Mirror Underground & The Crucible")`.)
(SET `RB_CH16_STEP = 3`, `V101 STORY_ACT = 5`, `V102 STORY_CHAPTER = 17`. The Blind Road `852 → 840 Blindwater → 841 Gloamwood Verge → 440 Gloaming` opens!)
--- END ---
```

---

## Chapter 16 Sidequests & Octave #7
- **Travelling Octave #7 (Umbreon Specialist · Map `420` Underveil Arch `[28, 30]`):** Moonlit undercity duel (`Umbreon 84`); banks the **Moon Stone / Dusk Stone**!
- **Dockside Poaching Ring Finale (`Map 420` Sunken Dock):** Frees Vex's final caged rare variants (`TM97 Dark Pulse` / `Choice Band`).
- **Open-Mat Dojo (`Cap 85` Catch-Up Mentor · Underveil):** Preps your Mega-enabled team for Act V!
