# Reboot Script — Chapter 10: "The Thaw & The Split Road" (Whalebone Road → Rimeholt → Ice Vault)

> **Canonical Lock:** Story Reboot Rev 2.1 (`PROPOSAL.md` §6, §12.1–12.5, §12.7–12.8).
> **Chapter State:** `V101 STORY_ACT = 3`, `V102 STORY_CHAPTER = 10`, `V159 RB_CH10_STEP`, `Cap = 63` (Anja · Gym 10 · Ice).
> **Choice Keys:** `:ch10_standoff` (`:astrid` / `:hollis` / `:mediate`) AND `:ch10_mila_split` (`:reid_returns` or `:stop_solis`, asked by Reid, if `:ch8_reids_bridge == :cover` / `:save_frostwick` / `:stop_solis`; reckless 3rd option triggers Choice Game Over `:GO_RB_ICE_FALL` without a warning box).
> **Animated Stage Tableau Hook:** `Prismfall::StageTableau.show("pf_stage_ch10_kyogre")` at Scene 10.3!
> **Exact Built Route:** `700` Hart's Run → `701` Hoarwood → `712` Whalebone Road → `300` Rimeholt → `313` Rimeholt Gym → `308` Whalebone Keep Ice Vault.

---

## Map 712 — The Whalebone Road (North Icewall Gate `[34..37, 1]` · Standoff Line `[34..37, 18]`)

### EV "RB Border Standoff & Tessa's Split Check" (Touch `[33..38, 19]` · `RB_CH10_STEP == 0` → `1` · Scene 10.1)
```
(Captain Astrid and Isenmar border shields face down Commander Hollis across the frozen whale-rib arch. Tessa steps squarely into the frost between them.)
[portrait: ASTRID, angry]
[name: Captain Astrid] One more boot past the whale-rib arch, Hollis, and Isenmar answers your waxed paper with steel!
[portrait: ASTRID, serious]
[name: Captain Astrid] We hauled our own timber and buried our own dead through three bad thaws. Crownhaven never sent a sled!
[portrait: HOLLIS, neutral]
[name: Commander Hollis] Your harbour shelf is already fracturing, Captain. Pride will not hold Lake Rime's bedrock together.
[portrait: HOLLIS, deadpan]
[name: Commander Hollis] Emergency Mandate Four covers the Icicle Plate. Lower your shields before your riders freeze in place.
[portrait: ASTRID, angry]
[name: Captain Astrid] Funny how every Crownhaven 'inspection' leaves an outer town emptier and your glass vaults heavier!
[portrait: TESSA, serious]
[name: Tessa] Stop—both of you! Pulling steel under this arch won't fix a thing—listen to what we found in the Ossuary!
[name: Tessa] \PN—we carried those rubbings half the length of Velmora. Tell them right now where you stand!

--- IF (`pf_chose?(:ch8_reids_bridge, :cover)` OR (`pf_chose?(:ch1_tide_stone, :turned_in)` AND `pf_chose?(:ch6_mirefen_strike, :convoy)`)) ---
(TESSA'S SPLIT TRIGGERED! Tessa stops mid-breath, staring at you as months of quiet friction finally break.)
[portrait: TESSA, shocked]
[name: Tessa] ...Wait. Stop. Why am I even looking at you to answer that?!
[portrait: TESSA, sad]
[name: Tessa] We patched up a bruised Wingull together on the Strand Road, \PN. I thought we were on the same side.
[portrait: TESSA, angry]
[name: Tessa] Then you covered up Reid's theft to my face—or signed outer towns over to Crownhaven whenever it got ugly!
[portrait: TESSA, sad]
[name: Tessa] I kept telling myself you had a plan. That if I just kept running beside you, you'd stop compromising.
[portrait: TESSA, angry]
[name: Tessa] Captain Astrid—if Isenmar's outer resistance has room for one more trainer, I'm done making excuses for them!
[name: Tessa] And \PN—I'm not throwing away everything we dug out of that Ossuary. Step forward, and you go through me!

BATTLE: [:RIVAL_TESSA, "Tessa", 2] — Field: :SNOWY_MOUNTAIN · 6 mons at Lv 59–61 (canLose = true)

[portrait: TESSA, sad]
[name: Tessa] ...That's it, then. I'm not even angry anymore, \PN. Just tired of guessing which version of you shows up.
[name: Tessa] Go ahead into Rimeholt. You walk your road—I'll hold the line for the towns you keep leaving behind.
(SET `pfm_set(:rb_tessa_split)`. Tessa joins Captain Astrid's outer line permanently until Act V's Festival!)
--- END SPLIT CHECK ---

(STILL CHOOSE STANDOFF POSITION — `:ch10_standoff`, `cancel=1`:)
> Stand beside Captain Astrid's outer line (`:astrid` — earns Astrid's respect + Outer Autonomy!)
> Step between both lines for Anja's League arbitration (`:mediate` — earns Astrid's respect!)
> Back Hollis's Mandate inspection order (`:hollis` — blocks Astrid's Ch 18 ceasefire!)

--- IF :astrid ---
[portrait: ASTRID, happy]
[name: Captain Astrid] Hah! Now THERE'S a circuit kid with iron in their spine instead of Crownhaven polish!
[portrait: HOLLIS, deadpan]
[name: Commander Hollis] Noted, \PN. I will add your name to the obstruction ledger—right beneath Captain Astrid's.

--- IF :mediate ---
[portrait: ASTRID, angry]
[name: Captain Astrid] League arbitration... tch. Fine. Warden Anja's word still means bedrock on Isenmar ice.
[portrait: HOLLIS, neutral]
[name: Commander Hollis] Acceptable. My column holds at the rib-arch until Warden Anja reviews the writ.

--- IF :hollis ---
[portrait: HOLLIS, neutral]
[name: Commander Hollis] Sensible. Finally, someone on this road understands chain of command. Stand down, Captain.
[portrait: ASTRID, angry]
[name: Captain Astrid] Carry Crownhaven's banner across our ribs, \PN. Just remember who you backed when the shelf breaks.
--- END ---

[portrait: ANJA, angry]
[name: Anja] Enough! Both columns drop your arms—nobody spills blood beneath Rimeholt's whale-ribs!
[portrait: ANJA, serious]
[name: Anja] The road stays under League peace until dawn. \PN, bring your boots to Lake Hall and earn Badge Ten.
(Hollis and Astrid withdraw; Rimeholt opens. SET `RB_CH10_STEP = 1`.)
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
(SE: Earthquake — A blinding sapphire crack splits the ancient ice floor beneath the Icicle Plate cradle!)
(SHOW ANIMATED STAGE TABLEAU: `Prismfall::StageTableau.show("pf_stage_ch10_kyogre", 2.4)`.)
(Dr. Solis hovers on a brass resonance rig above the shattering ice as KYOGRE surges upward from the abyssal sea-rift!)
[portrait: MILA, shocked]
[name: Mila] The whole glacier's screaming—\PN, look UNDER the ice! That shadow's bigger than Rimeholt's pier!
[portrait: SOLIS, serious]
[name: Dr. Solis] Extraordinary... Lake Rime's shelf was never inert bedrock. The Icicle Plate pinned a tidal counter-weight!
[portrait: SOLIS, happy]
[name: Dr. Solis] Extracting it has awakened the Sea Basin itself—Kyogre! Record every reading before the abyssal pressure spikes!
[portrait: MILA, panic]
[name: Mila] \PN! Look through the north gallery—Kyogre's storm-front is roaring straight down the Hoarwood toward FROSTWICK!
[portrait: MILA, angry]
[name: Mila] Gran won't leave the waystation! She keeps that stove lit for lost travellers—she'll never evacuate in time!
[portrait: MILA, sad]
[name: Mila] We can't save Frostwick AND stop Solis down here... \PN, we can't be in two places at once!
(HIDE STAGE TABLEAU: `Prismfall::StageTableau.hide`.)

--- IF `pf_chose?(:ch8_reids_bridge, :cover)` (REID'S UNANNOUNCED REDEMPTION RETURN!) ---
(Changed 2026-12-27, Claude, `PF-50`: he used to save both, and the choice was never asked. One sled-pack: the town or the crate.)
(SE: Anim/Thunderbolt — Gold lightning splits the frost curtains as Reid vaults down the upper stair!)
[portrait: REID, happy]
[name: Reid] Don't look like you've seen a ghost! Told you on that bridge I'd pay you back in full, \PN!
[portrait: MILA, shocked]
[name: Mila] Reid?! Where on earth did you drop out of?!
[portrait: REID, serious]
[name: Reid] Tracked Solis's freight up from the Ironway. Two sleds, and the first one's got your Plate crated already.
[name: Reid] I've got one sled-pack. I can run that crate down, or I can reach Gran's before the storm does. Not both.
[portrait: MILA, sad]
[name: Mila] Don't ask me that. I'll say Gran, and I'll say it every time. \PN... you call it.
> Get to Frostwick, Reid. (`:reid_returns` · Frostwick stands · Solis's first sled gets the Icicle Plate to Crownhaven)
> Run that crate down, Reid. (`:stop_solis` · Icicle Plate SAVED · Frostwick takes the storm)
> Cut Dr. Solis's drill cables right on the ice lip (CHOICE GAME OVER: `:GO_RB_ICE_FALL`)

--- IF :reid_returns ---
[portrait: REID, happy]
[name: Reid] Then Frostwick's got me. Nobody touches that stove on my watch!
[portrait: SOLIS, happy]
[name: Dr. Solis] Predictable sentiment. Enjoy the blizzard—the Icicle Plate transfers cleanly to Crownhaven.
[name: Reid] Guess covering for me wasn't such a bad bet after all, huh? Tear Solis's rig apart and calm that sea god—GO!

--- IF :stop_solis (you sent Reid) ---
[portrait: REID, shocked]
[name: Reid] ...The crate. Okay.
[portrait: MILA, sad]
[name: Mila] Gran... bolt the stove door and hang on in there! Please!
[portrait: REID, sad]
[name: Reid] I'll put it back in Anja's hands, Mila. Then I'm going straight down to your gran. I swear.

--- ELSE (NO COVER IN CH 8 — HARD CHOICE `:ch10_mila_split`, `cancel=0` — NO WARNING FOR GAME OVER!) ---
> Ride the sled-run to save Frostwick (`:save_frostwick` · Mila stays whole · Solis steals Icicle Plate)
> Stay in the Vault to stop Solis (`:stop_solis` · Icicle Plate SAVED · Frostwick takes heavy storm damage)
> Cut Dr. Solis's drill cables right on the ice lip (CHOICE GAME OVER: `:GO_RB_ICE_FALL` — "Under the Shelf")

--- IF :save_frostwick ---
[portrait: MILA, happy]
[name: Mila] Thank you, \PN—Gran and the waystation come first, every single time!
[portrait: SOLIS, happy]
[name: Dr. Solis] Predictable sentiment. Enjoy the blizzard—the Icicle Plate transfers cleanly to Crownhaven.
[portrait: MILA, serious]
[name: Mila] Let him run—we beat back Kyogre's surge right now and ride straight down the Hoarwood!

--- IF :stop_solis ---
[portrait: MILA, sad]
[name: Mila] Gran... bolt the stove door and hang on in there! Please!
[portrait: MILA, angry]
[name: Mila] If Solis escapes with that Plate, the whole coast drowns. Let's smash her drill and calm Kyogre NOW!

--- IF Cut Dr. Solis's drill cables right on the ice lip ---
(SE: Earthquake)
[portrait: MILA, panic]
[name: Mila] \PN—NO! Get back off the calved lip! Those anchor cables are holding the whole shelf together!
(SE: Earth4)
[portrait: SOLIS, serious]
[name: Dr. Solis] Unwise. Severing a load-bearing resonance tether on fractured shelf-ice yields only one outcome.
[portrait: SOLIS, neutral]
[name: Dr. Solis] A regrettable loss of field telemetry... and of a remarkably stubborn challenger.
(GAME OVER: `Prismfall.game_over(:GO_RB_ICE_FALL)` — "Under the Shelf".)
--- END ---

(KYOGRE BOSS BATTLE — 3-bar boss at Lv 65, `:catch => false`, `:KYOGRE_ISENMAR`!)
BATTLE: `Prismfall::Bosses.wild_battle(:KYOGRE_ISENMAR)`

[portrait: SOLIS, shocked]
[name: Dr. Solis] Tidal pressure collapsing—aborting extraction rig! This data set is already priceless.
(Solis retreats through the upper vent; SE: Earth4 — Kyogre dives back into the sea-rift, shearing Isenmar's southern shelf!)
[portrait: ANJA, shocked]
[name: Anja] Kyogre's parting wake just sheared Isenmar's southern shelf clean across the strait into Ossaria's dunes!
[portrait: ANJA, serious]
[name: Anja] Ashkaar's border forts won't see a sea god—they'll think Isenmar just struck first!
[portrait: MILA, serious]
[name: Mila] War-sleds are already massing up the Mast Glacier road! We reach Anchorhold, fly to Skyreach, and get the truth out!
(SET `RB_CH10_STEP = 3`, `V102 STORY_CHAPTER = 11`.)
```

---

## Chapter 10 Sidequests & Octave #4
- **Travelling Octave #4 (Vaporeon Specialist · Map `300` Rimeholt Harbour, `[29, 27]`):** Rain-soaked harbour duel (`Vaporeon 62`); banks the **Water Stone** for Act IV's Gift Eevee!
- **Missing Ferryman's Storm-Logs Finale (`Map 300` Sea-Cove):** Unlocks hidden **Lapras** cove encounter!
