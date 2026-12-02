# Proposal — Act 3 Batch 3K: Lucent City, Athenaeum, Speculum & Palace Gate (`8` Maps: `340–347`)

**Date:** 2026-12-01  
**Author:** Gemini (Act 3 World-Building & Antumbra Capital Pipeline)  
**Critic Certification (Pass 2):** **CERTIFIED GOLD PASS — `8 / 8` Maps PASS · `0` P0 · `0` P1 · Mean `9.29 / 10`** (`340: 9.3`, `341: 9.4`, `342: 9.5`, `343: 9.3`, `344: 9.3`, `345: 9.2`, `346: 9.1`, `347: 9.2`).  
**Build & Verification Proof:** `mapgen/layouts/lucent_town.py` (`8/8` strict BFS, passguard, `0` over_trigger including empty pages, `0` ice, `85/85` `ruby -c` clean, warp-symmetry & locked Batch 3L cross-warp coords verified), `build.py --strict --only 340 341 342 343 344 345 346 347` (**`8 maps; 0 warnings`**), `verify.py roundtrip maps_out/Data/Map34[0-7].rxdata` (**`8/8` byte-identical**), `0` Claude-owned paths touched.

---

## 1. Delivered Maps (`8` Maps — Complete Lucent Scholar Capital, Athenaeum, Speculum & Palace Gate)

| ID | Name | Size | Tileset | Field | Outdoor Rubric | Pass 2 Score | Highlights |
|---:|---|---:|---|---|---|---:|---|
| **340** | Lucent - Athenaeum Quarter | `46×44` | TS 60 | `:MINDSCAPE` | `L2 75.5 · L3 23.8 · bare 13.9 · bare3x3 0.4 · stacks 36.2 · mirror 2.2` | **9.3 / 10** | Ivory-marble scholar capital beneath the Speculum. Elevated Grand Athenaeum (`lb_council` -> `344`) with Dawn Secret Articles autorun (`V134 9 -> 10`, `V101=4`, `V102=14`, `SECRET_ARTICLES`, Ch14 card; safely placed at `(0,0)` with `else` guard), locked **Lucent Gym** (`lb_gate` at **`(35, 16)`** -> `350 (10, 15, up)`, `V134 < 4` gate, clear arrival **`(35, 17)`**), 3-wide NW Mirror-Arch Portal (`(4..6, 10)` -> `346`), Reflecting Pool Plaza + Fountain + Brass Astrolabe, PC (`LUC_PC` -> `341`, HealingSpot `[340, 10, 22]`), Mart (`LUC_MART` -> `342`), East Avenue -> `343`, West guarded gate -> `755` Widdershins Walk, SE Shattered Sky hook (`S137` -> `748`), Gate Scholar & reactive `S137` Seismograph Scholar. |
| **341** | Lucent Pokémon Center | `15×11` | TS 34 | `:NONE` | Interior | **9.4 / 10** | Certified Gold Standard `301/321` layout: pure void `5437`, 7-tile verified `0x8f` U-counter, Nurse + Healing balls + PC + unobstructed Town Map `size(2,1)`, Accord Broadcast CRT screen (`V134 >= 8` Voss / `S137` Fault), Wardens' Circular easel (Juno 11-draft speech + Kaito *"Stop at ten."*), Guest Rest Bench on both cushions `(2..3, 4)` (`V134 == 7` morning bell hook), Antumbra Novice & Accord Coachman, 3-wide exit <-> `340`. |
| **342** | Lucent Mart | `12×10` | TS 34 | `:NONE` | Interior | **9.5 / 10** | Certified Gold Standard `302/322` layout: pure void `5437`, 5-tile verified `0x8f` L-counter, late-Act-3 Lucent stock (`DUSKBALL`, `REPEATBALL`, `TIMERBALL`, `QUICKBALL`, `HYPERPOTION`, `MAXPOTION`, `FULLRESTORE`, `FULLHEAL`, `REVIVE`, `MAXREPEL`, `ESCAPEROPE`), Antumbra Shopper NPC, 2×2 doormat <-> `340`. |
| **343** | Lucent - Tribunal Ward | `44×34` | TS 60 | `:MINDSCAPE` | `L2 77.3 · L3 20.8 · bare 12.8 · bare3x3 0.5 · stacks 33.2 · mirror 4.4` | **9.3 / 10** | Formal judicial square east of `340` (`(0, 16..18)` <-> `340 (44, 24, left)`): cyan Glass Court Rotunda (`lb_lab`) flanked by Chancery & Synod wings, dynamic Court Doors, twin quad Accord Broadcast Screens (`(13..14, 15)` & `(28..29, 15)` showing Voss's `V134 >= 8` statement & `S137` Fault bulletin), Pamphlet Hawker (*"ROWAN: MONSTER OR MARTYR?"*), Accord Guard (*"Won by two."*), Court Clerk, Isenmar & Ossarian Observers, Meridian Lawyer, Press Reporter, Hierophant Chorister, Wardens' Coaches, `WISEGLASSES` / `FULLRESTORE` / hidden `NUGGET`. |
| **344** | Lucent Athenaeum - Great Reading Hall | `41×27` | TS 59 | `:MINDSCAPE` | Interior | **9.3 / 10** | Cruciform cathedral library: ivory-marble Provost's dais (`'Y'`) with rose oculus & mitered cyan-gold inlays, dark mahogany West Stacks (`'H'`) & 3-wide mahogany NW stair `(5..7, 7)` <-> `345`, and moonlit East Cloister Reflecting Alcove (`'G'`). **Provost Ilsa Marr** (`ILSA.png`) runs canonical *"Thinking Loudly"* (`V134 < 4 -> 4`, opens Gym 12) + post-Gym Mindscape seal scene with full white Tone wash & canonical `:not_yet` branch (`V134 == 5 -> 6`, `:ch13_remember`, `S135`). Cloister hosts **Juno & Ralts** (*"Veil"*, `V134 == 6 -> 7`, Ralts gated `>= 7`), **Kaito** (`:ch13_kaito`, gated `>= 6`), **Vesper** (sparring double first -> `pf_trial_talk(:VESPER_LUCENT)`), and Undercroft Jailer (`WICK'S LETTER`). |
| **345** | Lucent Athenaeum - Sealed Stacks | `35×31` | TS 59 | `:MINDSCAPE` | Interior | **9.2 / 10** | Subterranean mahogany archive crypt (`'H'`) ascending to an ivory-marble Concordance Sanctum (`'Y'`): canonical trainer **`[SUPERNERD, Lorimer]`** (`pbs/trainers.txt:24305`), Concordance Original glass vitrine (`mn_case_l/m/r`), Secret Articles plaque (*Article XIX "One in Keeping"*), Unread Shelf with bag-full-safe live **`ALAKAZITE`** Mega Stone hook (`12+` badges, `pf_mega_stone`), visible `SPELLTAG` / `TWISTEDSPOON` / `EXPCANDYL`, hidden `STARPIECE`, Sinistea companion, ascending stairs `(16..18, 28)` <-> `344 (6, 8, down)`. |
| **346** | The Speculum - Mirror City | `46×44` | TS 60 | `:INVERSE` | `L2 60.5 · L3 23.9 · bare 23.7 · bare3x3 0.5 · stacks 20.6 · mirror 0.5` | **9.1 / 10** | Haunting upside-down reflection city in the mirror-sky (`:INVERSE` field): asymmetric silver-slate & basalt cracked-glass sky-terraces, crystalline reflecting basins, violet/blue crystals & dream-trees, open 7-wide Upper Mirror Gallery framing the **Three Panes** `(21/23/25, 14)` clear of spires & stairs, live **Lector Saffi** (`pf_trial_talk(:SAFFI_SPECULUM)`), **Third Pane** (`pf_trial_talk(:THIRD_PANE)`), Antumbra Trials Board, postgame Dask & Ilsa hook at `(22, 10)` (`S160 & S270`), lagging reflection NPCs & six-wings lore, `DUSKBALL` / `RARECANDY` / hidden `STARPIECE`. South Mirror-Arch `(21..23, 40)` <-> `340 (6, 11, down)`; North Mirror-Gate `(21..23, 0)` <-> `347 (18, 26, up)`. |
| **347** | Palace of Glass - Gate of Veils | `36×28` | TS 60 | `:INVERSE` | `L2 58.9 · L3 23.7 · bare 26.9 · bare3x3 0.9 · stacks 35.1 · mirror 1.0` | **9.2 / 10** | Monumental mirrored gatehouse plaza leading into Archseer Imre Dask's Palace of Glass: locked **Palace Gatehouse Door** (`lb_council`) at **`(18, 9)`** -> `348 (2, 8, right)` (clear arrival **`(18, 10)`**), locked **East Courtyard Crypt Pavilion** (`lb_lab`) at **`(28, 18)`** -> `355 (16, 28, up)` (clear arrival **`(28, 19)`**), South Gate `(17..19, 27)` <-> `346 (22, 1, down)`, Veiled Synod Sentries, Archseer Dask's Reflection, Crypt Keeper, Proclamation Tablet, West Reflecting Cloister & SW violet crystal garden, Aegislash guard, `MAXREVIVE` & hidden `BIGPEARL`. |

---

## 2. Exact Warp & Cross-Batch Coordinate Contract

### Internal Bidirectional Warps (`340–347` — 100% Symmetric)
- **`340 ↔ 341` (`LUC_PC`)**: `340 (10, 21)` ↔ `341 (6..8, 10)` (arrive `340 [10, 22]` / `341 [7, 10, up]`)
- **`340 ↔ 342` (`LUC_MART`)**: `340 (7, 33)` ↔ `342 (5..6, 9)` (arrive `340 [7, 34]` / `342 [5, 9, up]`)
- **`340 ↔ 344` (`LUC_ATHENAEUM`)**: `340 (22, 11)` ↔ `344 (19..21, 25)` (arrive `340 [22, 12]` / `344 [20, 24, up]`)
- **`340 ↔ 343`**: `340 (45, 23..25)` → `343 (1, 17, right)` | `343 (0, 16..18)` → `340 (44, 24, left)`
- **`340 ↔ 346`**: `340 (5..6, 10)` → `346 (22, 39, up)` | `346 (21..23, 40)` → `340 (6, 11, down)`
- **`344 ↔ 345`**: `344 (6, 7)` → `345 (17, 27, up)` | `345 (16..18, 28)` → `344 (6, 8, down)`
- **`346 ↔ 347`**: `346 (21..23, 0)` → `347 (18, 26, up)` | `347 (17..19, 27)` → `346 (22, 1, down)`

### Locked Cross-Batch Warps to Batch 3L (`348, 350, 355` — Guarded with `pbRgssExists?`)
- **Lucent Gym (Athenaeum Mind Hall)**: `340 (35, 16)` → **`350 (10, 15, up)`** | Clear arrival on `340`: **`(35, 17)` facing `down`** (`tag==0`, passable, `0` events).
- **Palace of Glass - Hall of Mirrors**: `347 (18, 9)` → **`348 (2, 8, right)`** | Clear arrival on `347`: **`(18, 10)` facing `down`** (`tag==0`, passable, `0` events).
- **Palace of Glass - Undercroft of Echoes**: `347 (28, 18)` → **`355 (16, 28, up)`** | Clear arrival on `347`: **`(28, 19)` facing `down`** (`tag==0`, passable, `0` events).

---

## 3. Claude Integration Notes (Claude-Owned Paths Untouched)

1. **`pbs/town_map.txt:190` — Lucent Fly Point Recommendation:**
   Lucent's Town Map entry (`Point = 28,16,Lucent`) currently has no Fly destination coordinate. Recommended addition:
   - Update `pbs/town_map.txt:190` to:
     `Point = 28,16,Lucent,,340,10,22`
   - Verified passable, dry, `tag==0`, zero-event ivory marble porch tile `(10, 22)` directly in front of `Map 341` Lucent Pokémon Center on `Map 340` Lucent - Athenaeum Quarter (matches `HealingSpot = 340,10,22`).
2. **Story & Trial Flags Consumed (ZERO new flag IDs added to `mapgen/flags.yaml`):**
   - Uses only canonical `design/FLAGS.md` IDs: `V101` (`STORY_ACT`), `V102` (`STORY_CHAPTER`), `V134` (`CH13_STEP`), `S135` (`CH13_MINDSCAPE_DONE`), `S137` (`CH13_FAULT`), plus Core choices `:ch13_remember` and `:ch13_kaito`, and live Trials hooks `:VESPER_LUCENT`, `:SAFFI_SPECULUM`, `:THIRD_PANE`, `:PG_DASK_ILSA`, `:ANTUMBRA`, and `pf_mega_stone(:ALAKAZITE)`.
3. **Outbound Unbuilt Connections:**
   - West gate on `340 (0, 23..25)` → guarded `pbRgssExists?("Data/Map755.rxdata")` to `755` Widdershins Walk.
   - SE Observatory Apprentice on `340` → post-Fault (`S137`) guarded `pbRgssExists?("Data/Map748.rxdata")` hook to `748` The Shattered Sky.
