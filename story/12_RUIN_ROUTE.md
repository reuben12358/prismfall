# Story Bible 12: The Ruin Route *(PARKED ARCHITECTURAL SPEC)*

> [!CAUTION]
> **STRICTLY PARKED PER REBOOT RULE #10 (2026-12-07).**
> **DO NOT script, map, balance, or stage Ruin Route content until the Main Story (Prologue → 18 Gyms → Festival of Champions → Cap 100 Post-Game) is 100% complete and playable.**
> This document replaces the obsolete pre-reboot "23-Game-Over / Ch15 Giratina Look-Back / R1–R7" draft with a clean architectural placeholder so early-game engineers know *only* which silent Act I–III seed flags to preserve.

---

## 1. New Core Premise (Post-Main-Story Future Phase)

Instead of an alternate-universe death-ledger loop, the rebooted **Ruin Route** follows a protagonist pursuing a chilling, deliberate **ulterior motive**: **systematically bringing all seven kingdoms of Velmora to ruin from within.**

- **Tone:** Cold, strategic, psychologically devastating — *not* cartoonish destruction. The protagonist weaponizes every kingdom's existing fault lines (royal resentment of the Accord, Meridian's greed, Hollow grief, Isenmar's heating debt, Ashkaar's war pride, Ossaria's venality, Zenith's contempt for Nadir, and Antumbra's thinning Veil) while smiling politely to their traveling companions.
- **100% Pokémon-Native:** Every act of ruin uses **Pokémon, Plates, Imprints, Synchro-Collars, Plate Splitters, and Legendary awakenings** — zero Earth firearms or mundane weaponry.
- **Mastermind Arc Across All Seven Kingdoms:**
  - **Elowen:** Turn Queen Maelis, Briarwick, and Verdance against each other until the Evergreen Crown fractures under runaway Bleed.
  - **Isenmar & Ashkaar:** Deliberately pour fuel on the Thaw, the Light Stone dispute, and the Ossarian frontier so their Pokémon War escalates past any hope of a Glass Dunes truce.
  - **Ossaria:** Exploit Prince-Elector Kassan's greed and wake **Groudon** unchecked to swallow the caravan roads.
  - **Zenith & Nadir:** Play Voss's Directorate and Nadir's Hollow/Sump Barons directly into mutual devastation.
  - **Antumbra & Crownhaven:** Weaponize the Legend Plate splinter's **Ruin (*none*)** face as the seven kingdoms collapse into the final Act IV–V divergence.

---

## 2. Locked Divergence Point (End of Act III / Chapter 13)

- **Exact Point of No Return:** **End of Act III — Chapter 13 (Lucent Athenaeum, immediately before The Fault & *before* the Act V War erupts).**
- **Why Here:** By the end of Chapter 13, the player has visited every early-to-mid kingdom, met every core Warden and faction leader, watched Rowan unmasked, seen Kyogre wake at Rimeholt, witnessed Kaito's Marrowgate secret break open, and established all seven kingdoms' fault lines. Diverging violently at the close of Act III allows the entire second half of the game (Acts IV–V) to transform into an irreversible collapse of all seven realms *before* the war reaches the Glass Dunes.
- **Pre-Reboot Note:** All legacy pre-reboot references to "23 Ledger deaths", "Ch15 `:ch15_look_back`", "Mirrorwalk R1–R7", and "Aurelius reflection hijacker" are **retired** pending full Ruin Route design after Main Story completion.

---

## 3. Silent Act I–III Seed Flags Reserved in `10_CHOICES_ENDINGS.md`

Only these **eight lightweight, silent Act I–III flags** are reserved during Main Story implementation so the future Ruin Route can read them without rewriting Acts I–III:

| Seed Flag | Chapter | Silent Condition Recorded During Acts I–III |
| :--- | :-: | :--- |
| **`:ruin_seed_briarwick`** | Ch3 | PC silences the Glass-Struck Vespiquen (`:ch3_matriarch = silence`) AND exploits Tamsin's debt (`:tamsin_contract = quiet`) to erode Elowen's Warden unity. |
| **`:ruin_seed_ebbmouth`** | Ch4 | PC lets Marchetti arrest Teo (`:ebb_teo = stand_back`) to intentionally trigger the Ebbmouth dock strike against Isenmar & Meridian alike. |
| **`:ruin_seed_lumen`** | Ch5 | PC gives false Lowlight testimony (`:ch5_lowlight_testimony = mourner`) to maximize fear and push Valen toward the Mandate. |
| **`:ruin_seed_mirefen`** | Ch8 | PC leaks Corvin's Hollow ledger (`:mirefen_ledger = report_larch`) specifically to spark a crackdown between Zenith and Nadir. |
| **`:ruin_seed_caldera`** | Ch9A | PC overrides Cindervault's dampers (`:ch9_caldera = dampers`) AND backs Hrothgar's claim to the Light Stone (`:ch9_lightstone = dominar`) to prime Ashkaar for war. |
| **`:ruin_seed_thaw`** | Ch11 | PC publicly humiliates Anja (`:anja_exposed = expose`) to fracture Isenmar's leadership and harden Thane Eirik. |
| **`:ruin_seed_war_spark`** | Ch11 | PC withholds border warnings (`:war_warning = silent`) as Ashkaar's legions mass on Ossaria's dunes. |
| **`:ruin_seed_tribunal`** | Ch13 | PC condemns Rowan (`:ch13_rowan_testimony = condemn`), suppresses Kaito's Marrowgate confession (`:kaito_marrowgate = protect`), and exploits the Lucent chaos — arming the future **End-of-Act-III Point of No Return** once Ruin Route enters production. |

---

## 4. Production Gate

1. **Now:** Implement only the Main Story (`00_OVERVIEW` – `11_FINALE_LINES`) and quietly record the eight boolean seed flags above in Core state.
2. **Later (After Main Story & Cap 100 Post-Game Ship):** Expand this document into the full Act IV–V Ruin Route chapter bible, custom maps, and bespoke seven-kingdom collapse endings.
