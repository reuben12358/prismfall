# Reboot Script — Chapter 18: "Fire Meets Flood" (Wyrmrest → Reshiram → Tessa POV → Battle of the Glass Dunes)

> **Canonical Lock:** Story Reboot Rev 2.1 (`PROPOSAL.md` §8, §12.1, §12.4, §12.8–12.9).
> **Chapter State:** `V101 STORY_ACT = 5`, `V102 STORY_CHAPTER = 18`, `V167 RB_CH18_STEP`, `Cap = 90 → 95` (Sigrun · Gym 18 · Dragon).
> **Playable POV #5:** **TESSA (`Loadout 10`, Lv 87 · 6 mons · Bag `{MAXPOTION: 2, FULLRESTORE: 1, REVIVE: 2}`)** holding the Glass Dunes evacuation line (`920`)!
> **Delayed Consequence (`§12.4`):** **Astrid's Respect** (`:ch10_standoff != :hollis`) + **Bone-Carters' White Banner** (`:sq_bone_carters_banner_done`) unlocks **Astrid & Brann's Live Ceasefire**! Without it, choosing `:push_through` triggers **Earned Game Over #2: Warfront Collapse** (`:GO_RB_WARFRONT`); `:hold_line` is the hard 2-fight marshal gauntlet through.
> **Animated Stage Tableau Hook:** `Prismfall::StageTableau.show("pf_stage_ch18_reshiram")` at Scene 18.1!
> **Exact Built Route:** `860` Gloamwood → `861` Thornwar Marches → `872` Wyrmspine → `460` Wyrmrest → `474` Wyrmrest Gym → `865` Wyrmscar Depths → `920` Rimed Sands (Glass Dunes War-Front) → Flight to `893` Coronation Road `(52, 50, up)`.

---

## Map 474 — Wyrmrest Gym (Gym 18 · Dragon · Cap 90 → Unlocks Cap 95! · Warden Sigrun)
```
(Live Gym 18 battle stands: Flygon 90, Kommo-o 91, Dragonite 91, Haxorus 92, Dragapult 92, Salamence 94; TM59 Dragon Pulse + Badge 18 → **LEVEL CAP 95 UNLOCKED!**)
[portrait: SIGRUN, happy]
[name: Sigrun] Eighteen badges—every Warden across Velmora has signed your pass, \PN.
[portrait: SIGRUN, serious]
[name: Sigrun] My father Hrothgar's Ashkaar columns just met Isenmar's flood-line on Ossaria's dunes (`920`).
[name: Sigrun] Follow me into Wyrmscar Depths (`865`). If we wake the White Flame cleanly, Reshiram will carry us straight to the front!
(SET `RB_CH18_STEP = 1`. Wyrmscar Depths `865` opens.)
```

---

## Map 865 — Wyrmscar Depths (White-Flame Altar `[16, 11]` · Scene 18.1)

### EV "RB Reshiram Awakens Over the Draco Plate" (Touch `[15..20, 14]` · `RB_CH18_STEP == 1` → `2`)
```
--- IF CANON (`!Prismfall::Tallies.ruin?`) ---
(Amber heat shimmers off the vitrified canyon walls where the indigo-gold Draco Plate hums beneath ash.)
[portrait: SIGRUN, serious]
[name: Sigrun] Ancient Ashkaar lords swore their oaths on this stone, \PN—because the White Flame burns every lie away.
[portrait: SIGRUN, neutral]
[name: Sigrun] My father Hrothgar marched down onto those dunes thinking steel alone makes a king. Let's wake an older judge.
(SE: Anim/HyperBeam. SHOW ANIMATED STAGE TABLEAU: `Prismfall::StageTableau.show("pf_stage_ch18_reshiram", 2.6)`.)
(Above the glowing Draco Plate, RESHIRAM unfurls snow-white wings, igniting a towering pillar of golden fire!)
(The canyon roars like a waking furnace—blinding, pure, and fierce enough to turn the ash-clouds silver.)
[portrait: SIGRUN, happy]
[name: Sigrun] Truth doesn't burn to destroy—it burns to clear the smoke! Reshiram recognizes eighteen honest badges!
[portrait: SIGRUN, serious]
[name: Sigrun] Stand your ground, Challenger! Answer the White Flame with everything you carried here!
(HIDE STAGE TABLEAU: `Prismfall::StageTableau.hide`.)

BATTLE: `Prismfall::Bosses.wild_battle(:RESHIRAM_WYRMREST)` — 3 bars · Lv 90 · `:catch => false`

(The golden blaze settles into a warm halo. Reshiram lowers its radiant crest before you in solemn respect.)
[portrait: SIGRUN, happy]
[name: Sigrun] ...Not a single step back. Even my father would've dropped his lance watching that.
[portrait: SIGRUN, serious]
[name: Sigrun] Climb aboard, \PN! Reshiram's wings can carry us straight south over Ossaria's war-front!
(Reshiram spreads its luminous wings and rockets out of Wyrmscar into the storm-lit sky.)
(SET `RB_CH18_STEP = 2`. Fade to black — **CUT TO PLAYABLE POV #5: TESSA (`Loadout 10`)** on `Map 920` Rimed Sands!)

--- IF RUIN ROUTE (`Prismfall::Tallies.ruin?`) ---
(Sigrun plants herself before the White-Flame altar in iron silence, cloak whipping in the rising heat.)
[portrait: SIGRUN, angry]
[name: Sigrun] Sixteen stolen Plates wasn't enough for you. Even a dragon knows when a hunter has lost their soul.
(The canyon ignites around her in blinding amber light, forcing Sigrun back from the altar stone.)
(SHOW STAGE TABLEAU `pf_stage_ch18_reshiram` → `RESHIRAM_WYRMREST` turns its scorching fire on you → you claim the final Draco Plate, ignore the burning Glass Dunes below, and march straight to the Pilgrim Pass. `RB_CH18_STEP = 4`, `STORY_CHAPTER = 19`.)
```

---

## Map 920 — Rimed Sands (Playable POV #5 — TESSA · `Loadout 10` · Scene 18.2)
```
(Title Banner: "SIDE STORY — THE GLASS DUNES FRONT" / "TESSA". Player controls TESSA holding the frozen evacuation ridge!)
(Freezing sleet whips across the Rimed Sands as evacuation sleds rattle over half-frozen dunes.)
--- IF `Prismfall::Tallies.tessa_splits?` ---
[portrait: TESSA, angry]
[name: Tessa] Outer resistance, lock this berm! Nobody's letting Isenmar OR Ashkaar trample civilians!
[portrait: TESSA, serious]
[name: Tessa] Don't wait for Crownhaven's heroes to save us—we hold our own ridge right here!
--- ELSE (loyal) ---
[portrait: TESSA, serious]
[name: Tessa] Keep those medical sleds rolling west! Drop that supply crate and I'm making you carry it yourself!
[portrait: TESSA, happy]
[name: Tessa] Hold tight—\PN and Sigrun are coming off Wyrmrest's peak any minute now!
--- END ---

[name: Vanguard] Clear the berm! Ashkaar's spearhead doesn't stop for stray trainers!
BATTLE: [:ASHKAAR_SOLDIER_M, "Vanguard"] on `:GLASS_DUNES` (`canLose = true`)

(SE: Anim/HyperBeam — A blinding lance of white-gold fire parts the blizzard sky straight overhead!)
[portrait: TESSA, shocked]
[name: Tessa] ...Reshiram?! Wait—\PN actually brought the White Flame?!
[portrait: TESSA, happy]
[name: Tessa] Everybody down behind the ridge—here comes the heat!
(Interlude 10 ends, party heals, `RB_CH18_STEP = 3` → Scene 18.3!)
```

---

## Map 920 — The Rimed Sands (Battle of the Glass Dunes · Scene 18.3 · Delayed Consequence Check)
```
(Reshiram's white-gold torrent meets Kyogre's receding flood-sea straight across the canyon floor!)
(A wall of silver steam roars skyward, fusing miles of soaked desert sand into gleaming bottle-green glass.)

--- IF `Prismfall::Tallies.astrid_respect?(pfm?(:sq_bone_carters_banner_done))` — LIVE CEASEFIRE UNLOCKED! ---
(On the frozen ridge, Captain Astrid plants the Bone-Carters' White Banner high against the clearing sky.)
(Across the cooling glass, Warden Brann walks calmly out beside War-Commander Hrothgar's front line.)
[portrait: ASTRID, happy]
[name: Captain Astrid] Look at the glass beneath your boots, Hrothgar! That's what our stubborn pride bought us!
[portrait: ASTRID, serious]
[name: Captain Astrid] You and I aren't bleeding our people in the sleet just to keep Orin's Crucible fed!
[portrait: BRANN, serious]
[name: Brann] Lower your lances, Ashkaar! Look up—even the White Flame told us to drop the iron!
[portrait: BRANN, happy]
[name: Brann] Both kingdoms march on Crownhaven's Festival—NOT on each other!
(Row by row across the bottle-green flats, Ashkaar lances dip and Isenmar shields come down.)
[portrait: SIGRUN, happy]
[name: Sigrun] ...My father actually lowered his banner. I didn't think I'd live to see it.
[name: Sigrun] You saved thousands of lives today, \PN—not just by winning battles, by earning their trust!
[portrait: TESSA, happy]
[name: Tessa] Looks like the road to Crownhaven's open after all. Don't keep the Festival waiting, \PN.

--- ELSE — NO CEASEFIRE (TWO-FRONT GAUNTLET & WARFRONT COLLAPSE CHECK) ---
(Without Astrid's respect and the Bone-Carters' White Banner, neither army lowers its weapons!)
(Through the blowing steam, Ashkaar lances and Isenmar shield-columns close fast on the evacuation berms.)
[portrait: TESSA, angry]
[name: Tessa] Their flanks are pinching the medical sleds! If we bolt straight through the center, those civilians get crushed!
[portrait: SIGRUN, serious]
[name: Sigrun] Two full marshals on either ridge, \PN. Do we dig in and hold the sled-line, or force the center road?

> Hold the evacuation line with Tessa and Sigrun (`:ch18_front = :hold_line` — 2-fight `:GLASS_DUNES` gauntlet vs. Ember-Marshal Kael & Flood-Marshal Yrsa; survives cleanly!)
> Push straight through the center line to Crownhaven (`:ch18_front = :push_through` — EARNED GAME OVER #2: `:GO_RB_WARFRONT`!)
--- END ---

(SET `RB_CH18_STEP = 4`, `V102 STORY_CHAPTER = 19`.)
(Sigrun offers Salamence flight straight to Coronation Road `893 (52, 50, up)` — and remains available at `RB Sigrun (Flight)` `[21, 21]`!)
```
