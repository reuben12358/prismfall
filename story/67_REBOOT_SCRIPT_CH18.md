# Reboot Script — Chapter 18: "Fire Meets Flood" (Wyrmrest → Reshiram → Tessa POV → Battle of the Glass Dunes)

> **Canonical Lock:** Story Reboot Rev 2.1 (`PROPOSAL.md` §8, §12.1, §12.4, §12.8–12.9).
> **Chapter State:** `V101 STORY_ACT = 5`, `V102 STORY_CHAPTER = 18`, `V167 RB_CH18_STEP`, `Cap = 90 → 95` (Sigrun · Gym 18 · Dragon).
> **Playable POV #5:** **TESSA (`Loadout 10`, Lv 87 · 6 mons · Bag `{MAXPOTION: 2, FULLRESTORE: 1, REVIVE: 2}`)** holding the Glass Dunes evacuation line (`930`/`920`)!
> **Delayed Consequence (`§12.4`):** **Astrid's Respect** (`:ch10_standoff != :hollis`) + **Bone-Carters' White Banner** (`:sq_bone_carters_banner_done`) unlocks **Astrid & Brann's Live Ceasefire**! Without it, choosing `:push_through` triggers **Earned Game Over #2: Warfront Collapse** (with `WARNING:` box first); `:hold_line` is the hard gauntlet through.
> **Animated Stage Tableau Hook:** `Prismfall::StageTableau.show("pf_stage_ch18_reshiram")` at Scene 18.1!
> **Exact Built Route:** `860` Gloamwood → `861` Thornwar Marches → `872` Wyrmspine → `460` Wyrmrest → `474` Wyrmrest Gym → `865` Wyrmscar Depths → `920–930` Glass Dunes War-Front.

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

## Map 865 — Wyrmscar Depths (White-Flame Altar `[15, 12]` · Scene 18.1)

### EV "RB Reshiram Awakens Over the Draco Plate" (Touch `[15..20, 14]` · `RB_CH18_STEP == 1` → `2`)
```
(SHOW ANIMATED STAGE TABLEAU: `Prismfall::StageTableau.show("pf_stage_ch18_reshiram")` → `hold(2.6)`.)
(In the vitrified amber canyon above the glowing indigo-gold Draco Plate, RESHIRAM unfurls snow-white angel-dragon wings, igniting a towering pillar of incandescent golden fire!)
[portrait: SIGRUN, happy]
[name: Sigrun] Truth doesn't burn to destroy—it burns to clear the smoke! Reshiram recognizes eighteen honest badges!
(HIDE STAGE TABLEAU: `Prismfall::StageTableau.hide`.)

BATTLE: [:BOSS_RESHIRAM, "Reshiram"] — 3 bars · Lv 90 · `:catch => false` · Field: :SUPERHEATED / :GLASS_DUNES

(Reshiram bows its radiant crest, allowing you and Sigrun to climb aboard for the flight south to Ossaria's war-front!)
(Fade to black — **CUT TO PLAYABLE POV #5: TESSA (`Loadout 10`)** at `Map 930` Bone-Carters' Camp / `920` Rimed Sands!)
```

---

## Map 930 / 920 — Bone-Carters' Evacuation Line (Playable POV #5 — TESSA · `Loadout 10` · Scene 18.2)
```
(Title Banner: "SIDE STORY — TESSA · THE GLASS DUNES FRONT". Player controls TESSA holding the flooded evacuation ridge!)
[portrait: TESSA, serious]
[name: Tessa] (if loyal) Keep those medical sleds rolling west! \PN and Sigrun are coming in from Wyrmrest any minute!
[portrait: TESSA, angry]
[name: Tessa] (if split in Ch 10) Outer resistance, hold this berm! Nobody's letting Isenmar OR Ashkaar trample civilians!
(Tessa fights an advancing vanguard patrol at Lv 85–88; `canLose = true`. Win or lose, white-gold fire parts the blizzard sky overhead!)
[portrait: TESSA, shocked]
[name: Tessa] ...Reshiram?! \PN actually brought the White Flame!
(Fade back to PLAYER landing with Sigrun & Reshiram on `Map 920`!)
```

---

## Map 920 — The Glass Dunes (Battle of the Glass Dunes · Scene 18.3 · Delayed Consequence Check)
```
(Reshiram's white-gold torrent meets Kyogre's receding flood-sea across the canyon floor, fusing miles of soaked desert sand into gleaming bottle-green glass!)

--- IF (`:ch10_standoff != :hollis` AND `pfm?(:sq_bone_carters_banner_done)`) — LIVE CEASEFIRE UNLOCKED! ---
(Captain Astrid raises the Bone-Carters' White Banner on the frozen ridge while Warden Brann steps beside War-Commander Hrothgar across the glass!)
[portrait: ASTRID, happy]
[name: Captain Astrid] Look at the glass beneath your boots, Hrothgar! You and I aren't bleeding our people for Orin's Crucible!
[portrait: BRANN, serious]
[name: Brann] Lower your lances, Ashkaar! Both kingdoms march on Crownhaven's Festival—NOT on each other!
[portrait: SIGRUN, happy]
[name: Sigrun] ...They actually stopped. You saved thousands of lives today, \PN—not just by winning battles, by earning their trust!

--- ELSE — NO CEASEFIRE (TWO-FRONT GAUNTLET & WARFRONT COLLAPSE CHECK!) ---
(Without Astrid's respect + the Bone-Carters' White Banner, neither line lowers its weapons!)
SIGN: WARNING: Pushing blindly straight through both armies without a ceasefire will collapse the evacuation front (Game Over)!

> Hold the evacuation line with Tessa and Sigrun until civilians clear (`:hold_line` — Brutal 2-fight Lv 89–92 gauntlet, survives cleanly!)
> Push straight through the center line to Crownhaven (`:push_through` — EARNED GAME OVER #2: Warfront Collapse!)
--- END ---

(SET `RB_CH18_STEP = 2`, `V102 STORY_CHAPTER = 19`. The Pilgrim Road `892 → 880 Pilgrim Pass → 893 Coronation Road → 480 Crownhaven` opens!)
```
