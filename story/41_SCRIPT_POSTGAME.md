# Script: Post-Game (Cap 100) — "Fallmorn: The Sovereign's Registry & Endgame Suite"

> **Final playable script** for the **Cap `100` Post-Game** (**2026-12-07 Story Reboot**).
> **Unlock Condition:** Completing Chapter 21 (`40_SCRIPT_CH21.md`) on any ending except *The Gilded Chain* sets `S160 POSTGAME = ON` and **raises Player Level Cap to `100`**!
> **Scope by Ending:** **Full** (*Homecoming*, *Homecoming Unfinished*, *Empty Lighthouse*, *Long Vigil*, *Borrowed Crown*) · **Partial** (*Hollow Spring* & *Concord Dawn*: Spire + Tier 1 only) · **None** (*The Gilded Chain*).
> **100% Pokémon-World Soul:** Dedicated Pokédex-myth capture quests for all 7 Kingdom Legendaries (`Ogerpon, Pecharunt, Kyogre, Groudon, Zekrom, Reshiram, Giratina`), **100% Zygarde**, adopting **Type: Null (`Project NULL`)** by breaking its mask through trust, plus **23 Post-Game Quests** (`16_SIDEQUESTS_AND_BONDS.md`)!
> **Sources:** `08_ACT_V.md`, `05_ACT_V_SOVEREIGN_AND_POSTGAME.md`, `10_CHOICES_ENDINGS.md` §6, `16_SIDEQUESTS_AND_BONDS.md` (`PG_*` + `CR_LIN`), `design/CAMEOS.md` *(2026-12-06 lock: active cameos are `Shelly, Garret, Amaria & Titania, Shiv, Lin` + original `Zara`; removed Rejuvenation cameos `Venam/Melia/Alexandra` are NOT present; `Nova` stays parked with Ruin Route!)*.

## Conventions
- **Capture Rule:** Every post-game legendary is a `Prismfall::Bosses` encounter (`2–3` Bars, `:catch => :last_bar` — shatter the shields before Poké Balls lock on!). Gift legends (**Type: Null**, **Kubfu**, **Zygarde Cube**) follow dedicated trials.
- **Counter `V143` (`PG_STEP`):** `0` Morning After · `1` Sovereign's Registry Open (`S270`) · `2` Ferrow Lighthouse & Kestrel's Ghost Seat · `3` Valen's Memorial & Zygarde · `4` Spire & 18-Warden Lv 100 Gauntlet (`S266/S267`) · `5` Distortion Core (`S268`) · `6` Concord Zero (`S269`).
- **Quest Flags:** `S270 PG_LEGENDS_BOARD_OPEN` · `S271–S278` Tier 1 clears · `S279 PG_TIER2_RIFTS_OPEN` · `S280–S284` Tier 2 clears · `S285 PG_TIER3_APEX_OPEN` · `S286–S293` Tier 3 clears · `S294 PG_ARCEUS_CONVERGENCE_DONE`.

---

## P0. The Morning After (`S262 → V143 = 0`)
```
[if S263 PG_HOMECOMING_WORLD]
  (Morning above Pilgrim's Rest. Outside your window stretches a plain, ordinary blue sky — zero ripples, zero Bleed tint at the corners. Quarantine flags along the harbor lie folded.)
  (On the sill steams a warm cup of tea above a folded note in Larch's hand: "The Sovereign's Registry is open in the Spire lobby. Come once you've slept. — I.L.")
[if S264 PG_VIGIL_WORLD]
  (Morning. Crownhaven's sky shimmers faintly and quietly; the Plates sleep under the Crown.)
  [if :ch21_final == :keep] (You check your left hand on the blanket. Clean skin — for now.)
  (Note under a cup: "Registry. Spire lobby. When you've slept. — I.L.")
V143 = 0.
```

---

## P1. Professor Larch's Sovereign's Registry (`Concordance Spire Lobby`, `V143 == 0 → 1`, `S270`)
```
(The finished Concordance Spire lobby gleams in warm morning light. An easel holds eighteen neat columns of pinned Warden dispatches. Professor Larch stands beside it holding her mug.)
[portrait: LARCH, happy] Champion! Look here — every single Warden sent dispatches!
[name: Larch] Old legends that woke when the sky cleared, and chose not to sleep again.
[portrait: LARCH, neutral] They aren't bound anymore. They aren't anyone's property.
[name: Larch] Some want to test you. Some want a partner. One or two are marked in red.
[name: Larch] Respect the red, please.
[portrait: LARCH, smug] I named it the Sovereign's Registry. Dorian wanted "The Grand Tour." I won.
Switch S270 PG_LEGENDS_BOARD_OPEN = ON. V143 = 1.
```

### Tier 1 — Regional Encores, Companion Closures & Mythicals (`Lv 88–95`, `S271–S278`)
| Card | Quest & Key Scene |
| :--- | :--- |
| **`PG_MELOETTA`** (`S271`) | **Dorian's Grand Encore (`Crownhaven Opera Hall`):** Dorian's gold playbill: *"She held back in Act One so you could shine, darling. Opening Night is hers!"* Battle Dorian's Lv 100 troupe, then **Meloetta** (`2 Bars`, `:GRAND_STAGE`, `:catch => :last_bar`). Dorian: *"Take her on tour, darling. The whole world is a stage now."* |
| **`PG_OGERPON`** (`S272`) | **The Masks of Gloamwood (`Verdance Bride Tree`):** Juno: *"The Loyal Three stood at the border stones three centuries ashamed. Time someone told them Pecharunt's chains are gone."* Battle the freed Loyal Three, then **Ogerpon** across all four masks (`:catch => :last_bar` — finally joins your party!). |
| **`PG_PECHARUNT`** (`S273`) | **The Bitter Mochi Seal (`Lightless Deep`):** **Corvin** (if `CORVIN_FREED`, holding `pf_wenlow_tin`) or **Mother Gutter** follows Wenlow's last ward note to a dormant peach shell — **Larch's kelp tea** cracks the shell wide open! Battle & catch **Pecharunt** (`:catch => :last_bar`)! |
| **`PG_REGIS`** (`S274`) | **The Stonesleep Braille:** Sahar translates Stonesleep's un-tinted braille (*"It's an invitation!"*) across Ossaria, Isenmar, and Zenith, culminating in **Regigigas** inside Aurelia's Ruin Vault. |
| **`PG_LAKES`** (`S275`) | **The Three Mirror Lakes:** Archseer Dask & Ilsa trace three calm ripples (Lucent, Rime, Sallow) to **Uxie, Mesprit, and Azelf**. |
| **`PG_TYPENULL`** (`S276`) | **Type: Null Sanctuary — Project NULL Unmasked (`Cogsworth Black Site`):** Opened via `NULL CRADLE KEY` or **Calla** (`CALLA_ALIVE`), joined by **Redeemed Kestrel** (`!KESTREL_LOST`)! Shut down Quent's residual drones to find Voss's abandoned prototype shivering in its heavy iron mask. Per *Pokédex lore (shatters its own control mask when it finds a trusted partner)*, your gentle approach lets **Type: Null** crack its bolts loose and join you — alongside all **17 Memory Discs** & **Genesect**! |
| **`PG_KAITO_DOJO_SCROLLS`** / **`PG_KUBFU`** (`S277`) | **Kaito's Dojo Scrolls & Full Veteran Rematch (`Proving Ring / Ironreach`):** Kaito Ren grins, tying his black belt: *"Five rounds, no items. You're Champion — you can afford to lose!"* Unlocks **Kubfu**, both Scroll Towers, AND repeatable **Lv 100 Kaito Full Veteran Rematches** (`Machamp 100, Conkeldurr 100, Hawlucha 100, Mienshao 100, Sawk 100, Mega Lucario 100`)! |
| **`PG_ROAMERS`** (`S278`) | **Velmora Roamers & Mythicals:** Every Warden pins one regional rumor (Legendary Birds, Beasts, Lati@s, Heatran, Cresselia & Darkrai, Swords of Justice, Forces of Nature). |

### Tier 2 — Hairline Rifts & Shardfall Isles (`Lv 95–98`, `S279`, `S280–S284`)
*Unlocks after 4 Tier-1 clears + `S268`.* With Velmora's quarantine lifted, **Captain Edda's ferry** now sails straight to the outer **Shardfall Isles (`905`)**!
- **`PG_UBS`:** Eleven Bleed Rifts lingering while Giratina's wound mends (Ysolde: *"The Glass heals slowly — things slip through until it closes."*).
- **`PG_TAPUS`:** Guardians of the Shardfall Isles (`905`).
- **`PG_RUIN_QUARTET`:** King Aurelius's Four Cursed Stakes buried across four kingdoms (Sahar & Celestine).
- **`PG_PARADOX`:** Prism Echoes deep inside Shardfall's crater.
- **`PG_CALYREX`:** Crown of the Hoarwood (Anja & Ysolde's winter legend).

### Tier 3 — The 7 Kingdom Legendaries & The 18-Plate Convergence (`Lv 98–100`, `S285`, `S286–S294`)
Every story legendary fought earlier (`:catch => false`) returns for a dedicated **Pokédex-myth Cap-100 catch hunt (`:catch => :last_bar`)**:
1. **Kyogre** (Isenmar Ice Vault — Anja's skald horn) & **Groudon** (Duneholt Undersands — Sahar's bone-carters).
2. **Zekrom** (Cogsworth Storm Spire — Rook) & **Reshiram** (Wyrmscar Rift — **Sigrun** tests your truth first, since Reshiram chose her!) → unlocks **Kyurem**.
3. **Giratina Origin** (Antumbra Distortion Core `910` — P5 below!).
4. **Zygarde 100% Complete** (Valen's Memorial — P3 below!).
5. *(Together with Tier 1's **Ogerpon** & **Pecharunt**, all 7 Kingdom Legendaries are catchable!)*
6. **`PG_ARCEUS` — The 18-Plate Convergence (`S294`):** All eighteen Wardens kneel empty-handed around the Concordance Ring to witness **Arceus (`Lv 100`, 4 Bars, Legend Plate, `:catch => :last_bar`)**:
   ```
   [name: Arceus] Little light. You came back.
   [name: Arceus] I said I would not take what is not given. Will you grant me a test?
   (On capture:)
   [name: Arceus] Then I will walk with you a while. Not chained. Not bought. Given.
   ```

---

## P2. Companion Closures: Lighthouse, Kestrel's Ghost Seat, Studio & Voss's Sunrise (`V143 >= 1 → 2`)

### Ferrow's Landing Lighthouse — **Hesper Vane & Kestrel's Ghost Seat**
```
(Top of Ferrow's Lighthouse. Hesper Vane polishes the brass lens without turning round.)
[portrait: HESPER, neutral] Sprog. Edda swore you'd climb these stairs eventually.
[portrait: HESPER, sad] Tell me about Morwen's last night. You were five. Tell me anyway.
[if S141 CH15_ECHO_DONE]
  (You tell her everything — Ines at the door, the blue Chandelure echo, Mismagius covering your eyes, "I'll carry the name.")
  [portrait: HESPER, sad] [emote: dots] ...I spat on her grave. In front of the boy.
  [portrait: HESPER, neutral] (laying down the cloth) I'm taking the ferry to Gravenmoor.
  [name: Hesper] Time I apologized. The ferries sail again now.
[if !KESTREL_LOST]
  [portrait: HESPER, smug] And Kestrel writes every week now. Awful handwriting.
  [name: Hesper] Ysolde offered him Gravenmoor's Ghost seat, and he's complaining about the damp!
  [name: Hesper] I framed his worst letter right beside the lamp.
[else]
  [portrait: HESPER, sad] I still light the lamp for the boy every night. Nobody needs it.
V143 = 2.
```
- **Rook & Tamsin's Loom & Sound Studio (`Briarwick / Lumen`):** Visit their sunlit joint workshop — silk looms humming quietly beside Rook's un-sponsored acoustic desk!

### **`PG_VOSS_SUNRISE` (If `PC_SPARED_VOSS` — Basilica Detention Terrace at Dawn)**
```
(Early morning on the Basilica's eastern parapet. Under quiet Wardguard watch sits Aurelian Voss in a wheeled chair, wrapped in a plain wool blanket, Professor Larch standing calmly beside him with two mugs.)
[portrait: VOSS, sad] You saved my life when Judgment fell. Bad return on investment.
[portrait: LARCH, neutral] Shut up and look east, Aurelian.
(Gold daylight climbs cleanly over the clouds — zero Lattice towers, zero neon hum, zero Bleed.)
[portrait: VOSS, neutral] ...Twenty-five years building a machine to hold the sky.
[portrait: VOSS, happy] It really doesn't need an engine after all, does it, Imelda?
[portrait: LARCH, sad] Never did. Drink your kelp tea.
```

---

## P3. Valen's Memorial: **`Zygarde` Chooses (`PG_ZYGARDE`, `V143 >= 1 → 3`)**
```
(Crownhaven's Basilica Garden. Brann forged Sovereign Valen's memorial from the empty Crown's ring — plain dark iron on granite, zero statue. Resting on the stone glows a single emerald Zygarde Cell.)
[if ILSA_RECONCILED]
  (Ilsa sits on the steps with her earmuffs looped loosely round her neck, smiling softly.)
[if ZYGARDE_CHOOSES]   # Valen Bond >= 3 OR ILSA_RECONCILED
  (The green Cell floats off the granite and settles warmly into your open palm!)
  [if ILSA_RECONCILED]
    [portrait: ILSA, neutral] He asked it on his last night if he had been wrong.
    [name: Ilsa] It never answered him. Choosing you — I think that's its answer.
  RECEIVE: ZYGARDE CUBE (completes the Velmora Cell hunt; unlocks 100% Zygarde in Tier 3!).
[else]
  (The single Cell glows steadily on the iron ring, waiting.)
V143 = 3.
```

---

## P4. Endgame Battle Facilities: **The Concordance Spire & `PG_18_WARDEN_GAUNTLET`** (`S266`, `S267`, `V143 >= 1 → 4`)
- **The Concordance Spire (`S266`):** Crownhaven's premier **Lv 100 Battle Tower** (Singles, Doubles, Multi-Partner with any Close-Bond companion!).
- **`PG_18_WARDEN_GAUNTLET` (`S267`) — The 18-Warden Lv 100 Gauntlet:**
  - Challenge all **18 Wardens back-to-back at Level 100** in **EXACT Reboot Gym 1–18 Order**:
    `1. Kaito Ren (Lv 100 Mega Lucario & Sawk)` → `2. Dorian Pell (Lv 100 Meloetta)` → `3. Tamsin` → `4. Marisol` → `5. Rook` → `6. Sahar` → `7. Corvin` → `8. Brann` → `9. Juno` → `10. Anja` → `11. Odessa` → `12. Ilsa` → `13. Bastian` → `14. Ysolde` → `15. Magnus` → `16. Nyx` → `17. Celestine` → `18. Sigrun (Lv 100 Mega Salamence)`!
  - In *Homecoming*, all 18 battles run **fieldless** (*"No fields, no Plates — just us and what we taught our partners."*). Any Warden who refused in *Homecoming, Unfinished* leaves an empty pedestal displaying their `11_FINALE_LINES.md` §3 epilogue slide.
  ```
  [portrait: KAITO, happy] First on the bill again, kid! Zero seals to Champion — show us!
  [portrait: DORIAN, happy] Second act, full house, Meloetta in prime voice! Places, darling!
  [portrait: SIGRUN, neutral] All eighteen of us in order. No Plates. Just trainers.
  V143 = 4.
  ```
- **Eevee Octave Rematch:** Vesper Lindqvist & the 8 Choir singers host repeatable Lv 100 Z-Move exhibition runs in the Memorial Garden (`489`).

---

## P5. Antumbra Distortion Core (`910`, `S268`, `V143 >= 4 → 5`)
Archseer Dask waits by Vigil's Grave Glass: *"The tear in Giratina's side never closed. Don't look back on the way in — habit by now, isn't it?"*
- Traverse the inverted labyrinth (`910`) to rematch and capture **Giratina Origin** (`Lv 98`, Griseous Core, `:catch => :last_bar`).
- On capture or victory, the Glass seam quiets — sealing runaway Bleed rifts across Velmora (`S268 = ON`).

---

## P6. Concord Zero — Dr. Quent's Post-Game Teaser Arc (`S269`, `V143 == 5 → 6`)
*(Opens after clearing the 18-Warden Gauntlet `S267`, or immediately on Concord Dawn!)*
```
(Pinned alone on Larch's Registry board hangs a stark black card bearing Dr. Percival Quent's neat ink: "Your resonance readings were the loveliest thing I ever measured. I kept a copy. — P.Q.")
[portrait: LARCH, angry] ...He kept them.
Switch S269 PG_CONCORD_ZERO = ON. V143 = 6.
```
1. **The Readings:** Calla (`CALLA_ALIVE`) or Larch traces ghost Meridian payments down into a sealed Lumen Spire sub-basement.
2. **Zero:** Quent wired a stolen Engine fragment to your Ch14 telemetry logs — cultivating a hollow mirror-echo modeled on `UNIMPRINTED-01`.
3. **Retention:** Defeat the typeless Resonance Echo and Quent's Lv 100 team (*"Indefinite! I wrote 'indefinite' on the form!"*), followed by Commander Marchetti's arrest (if `MARCHETTI_TURNED`) or Quent slipping into the dark.

---

## P7. Optional Sister-Game Forefathers Cameos (`design/CAMEOS.md`, Active Roster!)
Accessible purely through Giratina's hairline Glass rifts (**never** in the main story or Festival; per the 2026-12-06 roster lock, ONLY these five active cameos + original Riot Punk Zara exist):
1. **`CR_LIN` — "the meteor champion" (`FESTIVAL_LIN`, Reborn — Lv 100 Post-Game Superboss!):**
   - Hesper spots *"a green-haired woman who speaks without capital letters"* at Ferrow's Lighthouse Lamp Room (`106`) at night; she challenges you inside the **Distortion Core antechamber (`910`)**!
   - **Dynamic Ending Line:** *Homecoming:* `"you gave it back. good. i couldn't."` · *Long Vigil:* `"you kept it. i kept mine too. look at us."` · *Concord Dawn:* `"it's quiet, isn't it. for a while."`
   - **Battle:** `Prismfall.cameo_battle(:FESTIVAL_LIN, "Lin", 1)` — **Lv 100 Superboss**, Ace: **Togekiss (`Oblivion Wing`)**! Rewards the **Ledger Lens** Key Item and a lowercase lighthouse note: `"see you in the next one."` (`S188 = ON`).
2. **Shelly (`FESTIVAL_SHELLY` v2, Reborn):** Lv 100 Doubles rematch at Gossamer Deepwood's dew-pond (`525`).
3. **Garret (`FESTIVAL_GARRET` v2, Desolation):** Lv 100 rematch in Ironreach's lower shafts (`263`) + gentle Marrowgate *Eden* rumor (deliberate kindness, never hijacking Desolation's plot).
4. **Amaria & Titania (`FESTIVAL_AMARIA` + `FESTIVAL_TITANIA` v2, Reborn):** Lv 100 Doubles rematch in Drowned Aurelia (`824–826`, *Lapras "Deliverer"* & *Aegislash*).
5. **Shiv (`FESTIVAL_SHIV` v2, Desolation):** Lv 100 rematch in Gloaming's dusk-chapels (`440`, high-HP *Ambipom*).
6. **Riot Punk Zara (`PUNK_ZARA`, Original Nadir Muralist):** Repeatable Moon Market rematches (`423`) with Grafaiai *"Stencil"* & Toxtricity *"Voltage"*.
*(Note: Desolation's **Nova** (`FESTIVAL_NOVA` v1) appears exclusively on the **Ruin Route**!)*
