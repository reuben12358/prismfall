# Reboot Script — Chapter 10: "The Thaw & The Split Road" (Whalebone Road → Rimeholt → Ice Vault)

> **Canonical Lock:** Story Reboot Rev 2.1 (`PROPOSAL.md` §6, §12.1–12.5, §12.7–12.8).
> **Chapter State:** `V101 STORY_ACT = 3`, `V102 STORY_CHAPTER = 10`, `V159 RB_CH10_STEP`, `Cap = 63` (Anja · Gym 10 · Ice).
> **Choice Keys:** `:ch10_standoff` (`:astrid` / `:hollis` / `:mediate`) AND `:ch10_mila_split` (`:reid_returns` auto if `:ch8_reids_bridge == :cover` / `:save_frostwick` / `:stop_solis`).
> **Animated Stage Tableau Hook:** `Prismfall::StageTableau.show("pf_stage_ch10_kyogre")` at Scene 10.3!
> **Exact Built Route:** `700` Hart's Run → `701` Hoarwood → `712` Whalebone Road → `300` Rimeholt → `313` Rimeholt Gym → `308` Whalebone Keep Ice Vault.

---

## Map 712 — The Whalebone Road (North Icewall Gate `[34..37, 1]` · Standoff Line `[34..37, 18]`)

### EV "RB Border Standoff & Tessa's Split Check" (Touch `[33..38, 19]` · `RB_CH10_STEP == 0` → `1` · Scene 10.1)
```
(Captain Astrid and Isenmar border shields face down Commander Hollis and Roman across the frozen road. Tessa steps squarely into the gap between them.)
[portrait: ASTRID, angry]
[name: Captain Astrid] One more boot past the whale-rib arch, Hollis, and Isenmar answers with steel!
[portrait: HOLLIS, neutral]
[name: Commander Hollis] The Mandate covers Lake Rime's Icicle Plate, Captain. Lower your shields.
[portrait: TESSA, serious]
[name: Tessa] Stop—both of you! \PN, tell them what we found in the Ossuary—tell them where you stand!

--- IF (`pf_chose?(:ch8_reids_bridge, :cover)` OR (`pf_chose?(:ch1_tide_stone, :turned_in)` AND `pf_chose?(:ch6_mirefen_strike, :convoy)`)) ---
(TESSA'S SPLIT TRIGGERED! Tessa turns coldly toward you.)
[portrait: TESSA, angry]
[name: Tessa] Wait—why am I even asking you?!
[portrait: TESSA, sad]
[name: Tessa] You covered up Reid's theft to my face—or signed every outer town over to Crownhaven whenever it got messy!
[portrait: TESSA, angry]
[name: Tessa] Captain Astrid—I'm standing with Isenmar's outer resistance. And \PN, if you step forward, I'm not stepping aside!

BATTLE: [:RIVAL_TESSA, "Tessa", 2] — Field: :ICY · 6 mons at Lv 59–61 (Ampharos 59, Leavanny 59, Velmoran Seaking 60, Stoutland 60, Alcremie 60, Corviknight 61; canLose = true)

[portrait: TESSA, sad]
[name: Tessa] ...Go ahead into Rimeholt. We're not traveling together anymore.
(Tessa joins Captain Astrid's line permanently until Act V's Festival!)
--- END SPLIT CHECK ---

(STILL CHOOSE STANDOFF POSITION — `:ch10_standoff`:)
> Stand beside Captain Astrid's outer line (`:astrid` — earns Astrid's respect + Outer Autonomy!)
> Step between both lines to demand Anja's League arbitration (`:mediate` — earns Astrid's respect!)
> Back Hollis's Mandate inspection order (`:hollis` — blocks Astrid's Ch 18 ceasefire!)

(After the standoff eases under Warden Anja's arrival from `[35, 1]`, Rimeholt opens. SET `RB_CH10_STEP = 1`.)
```

---

## Map 313 — Rimeholt Gym (Gym 10 · Ice · Cap 63 · Warden Anja)
```
(Live Gym 10 battle stands: Alolan Ninetales 61, Cloyster 61, Glalie 62, Cetitan 63, Avalugg 63, Mamoswine 65; TM72 Avalanche + Badge 10.)
[portrait: ANJA, happy]
[name: Anja] Steady as glacial bedrock. Badge Ten is yours, \PN.
[portrait: ANJA, serious]
[name: Anja] Come quickly—my ward-bell just rang from the Whalebone Keep Ice Vault (`308`). Someone's drilling into Lake Rime!
(SET `RB_CH10_STEP = 2`. Whalebone Keep Ice Vault `308` opens.)
```

---

## Map 308 — Whalebone Keep - Ice Vault (South Depths `[15..17, 30]` · ACT III SET-PIECE)

### EV "RB Kyogre Awakens & Mila's Split Road" (Touch `[15..17, 22]` · `RB_CH10_STEP == 2` → `3` · Scene 10.3)
```
(SE: earth_quake_heavy — A blinding sapphire crack splits the ancient ice floor beneath the Icicle Plate cradle!)
(SHOW ANIMATED STAGE TABLEAU: `Prismfall::StageTableau.show("pf_stage_ch10_kyogre")` → `hold(2.4)`.)
(Dr. Solis hovers on a brass resonance rig above the shattering ice as KYOGRE surges upward from the abyssal sea-rift!)
[portrait: SOLIS, serious]
[name: Dr. Solis] Fascinating... Lake Rime's shelf was acting as Kyogre's tidal counter-weight. Extracting the Icicle Plate wakes it!
[portrait: MILA, panic]
[name: Mila] \PN! Look at the north ridge—Kyogre's blizzard-front is pouring straight down the Hoarwood toward FROSTWICK!
[portrait: MILA, angry]
[name: Mila] Gran's still in the Waystation! We can't be in two places at once!
(HIDE STAGE TABLEAU: `Prismfall::StageTableau.hide`.)

--- IF `pf_chose?(:ch8_reids_bridge, :cover)` (REID'S UNANNOUNCED REDEMPTION RETURN!) ---
(SET `:ch10_mila_split = :reid_returns` automatically!)
(SE: Anim/Thunderbolt — A crackling arc of gold lightning and Stoutland's deep bark carve straight across the whiteout from the upper stairs!)
[portrait: REID, serious]
[name: Reid] Don't look so surprised! Told you I owed you one, \PN!
[portrait: MILA, shocked]
[name: Mila] Reid?! Where on earth did you come from?!
[portrait: REID, happy]
[name: Reid] Me and Frostwick's sled-pack are holding the Hoarwood pass! You and Mila stop Solis and calm Kyogre—GO!
(Reid charges down the Hoarwood trail into the blizzard; you keep the Icicle Plate AND Frostwick survives!)

--- ELSE (NO COVER IN CH 8 — HARD CHOICE `:ch10_mila_split`!) ---
(If Plates Lost Ledger == 7, display `WARNING: Letting Solis take the Icicle Plate will give Orin 8 Plates and trigger Premature Crucible Ignition at the end of Act IV!`)
> Ride the sled-run down the Hoarwood to save Frostwick (`:save_frostwick` · Mila stays whole · Solis steals Icicle Plate)
> Stay in the Vault to stop Solis & keep the Icicle Plate (`:stop_solis` · Icicle Plate SAVED · Frostwick suffers heavy blizzard damage; Orin's relief airships move in)
--- END ---

(KYOGRE BOSS BATTLE — 3-bar boss at Lv 65, `:catch => false`, Field: :WATER_SURFACE / :ICY!)
BATTLE: [:BOSS_KYOGRE, "Kyogre"] — 3 bars · Lv 65 · `:catch => false`

(Calmed by your team, Kyogre dives back through the cracked sea-rift—its shockwave fractures Isenmar's southern shelf!)
[portrait: ANJA, serious]
[name: Anja] The shelf just broke clean into Ossaria's dunes... Ashkaar's border forts will think Isenmar attacked!
[portrait: MILA, serious]
[name: Mila] The Mast Glacier road (`720 → 721 → 730 Anchorhold`) is already mobilizing war-sleds! We have to reach Skyreach!
(SET `RB_CH10_STEP = 3`, `V102 STORY_CHAPTER = 11`.)
```

---

## Chapter 10 Sidequests & Octave #4
- **Travelling Octave #4 (Vaporeon Specialist · Map `300` Rimeholt Harbour, `[26, 18]`):** Rain-soaked harbour duel (`Vaporeon 62`); banks the **Water Stone** for Act IV's Gift Eevee!
- **Missing Ferryman's Storm-Logs Finale (`Map 300` Sea-Cove):** Unlocks hidden **Lapras** cove encounter!
