# Core UI Wave 11 (FINALE) — Complete `UI/Battle/` HUD Suite (`27/27` Remaining PNGs -> `100%` Core UI Coverage)

## Summary
- **Completion Milestone:** Completes ALL remaining **27 PNGs** in `Graphics/UI/Battle/` (5 Databoxes, 7 Overlays, 5 Cursors, 10 Icons & Accents) in Pokémon Prismfall's signature **Velmora Royal** midnight-navy, antiqued & burnished brass, warm-ivory porcelain, and jewel palette — harmonized pixel-for-pixel with Wave 5 (`EBDX`), Wave 9 (Minigames), and Wave 10 (`types.png`, `Battle/ability_bar.png`, `Battle/icon_statuses.png`), bringing Core UI Waves 1–11 to **100% coverage** of every player-facing UI screen.
- **Files Produced:** **27 PNGs** (`81/81` atomic triple-synced independent copies, `nlink == 1`, 100% SHA-256 identical).
- **Zero Collateral Edits:** Wave 10's locked `Battle/ability_bar.png` (`1f0e5ead...`) and `Battle/icon_statuses.png` (`96fbe463...`) remain byte-for-byte untouched across all three sync roots, along with `EBDX/` and every prior UI suite.

## Pixel, Engine Coordinate, Slice-Grid & WCAG Contrast QA
- **Exact Dimension & Crisp Pixel Parity:** `27/27` exact `(W×H)` match vs stock Essentials v21.1 PNGs; `27/27` `mode='RGBA'`; `27/27` `exact2x=True`; `27/27` `semi=0` (including crisp opaque medallion upgrades for `icon_primal_Groudon.png` and `icon_primal_Kyogre.png`, eliminating stock's blurry alpha halo).
- **Essentials v21.1 Ruby Script Coordinate Parity (`Battle_Scene_Objects.rb`, `Battle_Scene_Menus.rb`, `Battle_Scene_Initialize`, `Battle_Scene_Animations`, `SafariDataBox`, `BattleArena`):**
  - **Databoxes (`5/5`):** Exact HP trough alignment (`x = @spriteBaseX + 102`, `y = 40`, `96×6` -> Player `x=136..231`, Foe `x=118..213`), Player EXP bar trough (`x = 40..231`, `y = 74..77`, `192×4`), HP numbers clear Warm Ivory bay (`x = 114..237`, `y = 52..67`), and clear ivory placement zones for Name/Gender/Lv/Status/Mega/Owned icons. Player boxes echo Wave 10's Sapphire-Navy + Brass foundation; Foe boxes echo Wave 10's Plum-Ruby + Brass foundation; Safari box uses Forest-Emerald Expedition trim + right-side Safari Ball crest clear of `"Safari Balls"` (`30,14`) and `"Left: N"` (`30,44`).
  - **Overlays (`7/7`):** `overlay_message.png` (`512×96`), `overlay_command.png` (`512×96`, transparent right half `x=248..511` for 4 overlapping `130×46` command buttons), and `overlay_fight.png` (`512×96`, 4 machined recessed midnight-navy move sockets + right `388..507` Type/PP plaque centered cleanly around Wave 10 `types.png` at `(416,20)` and `PP` at `(448,56)`). `overlay_hp.png` (`96×18`) renders 3 jewel-bright bars (Emerald, Burnished Amber, Blazing Ruby) with a clean `2px` top specular highlight; `overlay_exp.png` (`192×4`) renders luminous Prism-Cyan/Sapphire; `overlay_lineup.png` (`440×8`) tapers cleanly for `mirror=true` (Player) & unmirrored (Foe) with `32px` ball-pedestal pips; `overlay_lv.png` (`22×14`) renders a crisp tapered `Lv` glyph in `#141C32`.
  - **Cursors (`5/5`):**
    - `cursor_command.png` (`260×460`, `10 × 2 × 130×46`) matches `CommandMenu::MODES` rows `0..9` (`FIGHT`, `POKéMON`, `BAG`, `RUN`, `CALL`, `BALL`, `ROCK`, `BAIT`, `BALL`, `CANCEL`), with selected buttons rising cleanly over the `4px` shared seam in blazing champagne-brass double borders.
    - `cursor_fight.png` (`384×874`, `19 × 2 × 192×46`) matches `PBS/types.txt` & Wave 10 `types.png` rows `0..18` (`Normal`..`Fairy`). Explicitly tunes Essentials' move-name color sample pixel `(10, r*46 + 34)` (`Battle_Scene_Menus.rb` L359) to a rich, deep type-matched jewel tone for EVERY ONE of the 19 types so move names pop with **WCAG AAA** contrast on Warm Ivory plates (fixing stock's unreadable pale-pink Fairy text!).
    - `cursor_mega.png` (`150×92`, `2 × 150×46`) & `cursor_shift.png` (`196×46`) dock flush atop `overlay_fight.png` at exact `FightMenu` coordinates (`x=120/204`, `x=4`, `y=self.y - 46`).
    - `cursor_target.png` (`472×276`, `6 × 2 × 236×46` / `170×46` small) uses rich dark sapphire (Ally) & garnet-plum (Foe) plates on BOTH unselected & selected states so Essentials' light cream `TargetMenu::TEXT_BASE_COLOR = #F0F8E0` maintains AAA legibility across every state.
  - **Icons & Accents (`10/10`):** Jewel-crafted party lineup Poké Balls (`icon_ball`, antiqued-bronze hollow `icon_ball_empty`, muted cool-slate `icon_ball_faint`, amethyst-and-amber `icon_ball_status`), unbroken dark-contoured prismatic `icon_mega.png` DNA helix, crisp `#141C32` `icon_numbers.png` (`11 × 16×14`: `0–9` & `/`), gilded `icon_own.png` caught emblem, molten-ruby `Ω` `icon_primal_Groudon.png` & abyssal-sapphire `α` `icon_primal_Kyogre.png` crests (`semi=0`), and crisp Battle Arena `judgment.png` (`○ / × / △`, `3 × 32×32`).
- **WCAG Contrast Audit (100% AAA Verified):**
  - Databox Name & Safari text (`#484848`) vs Warm Ivory (`#FAF5E8`): **`8.40:1`** (AAA)
  - Battle Message / Command Prompt / Fight PP (`#505058`) vs Warm Ivory (`#FAF5E8`): **`7.34:1`** (AAA)
  - `overlay_lv.png` & `icon_numbers.png` (`#141C32`) vs Warm Ivory (`#FAF5E8`): **`15.53:1`** (AAA)
  - `cursor_fight.png` ALL **19/19** move types sampled at `(10, r*46 + 34)` vs Warm Ivory (`#FAF5E8`): **min `8.64:1`** (`Electric`) — **ALL 19/19 AAA**
  - `cursor_command.png` ALL **10/10** command buttons (Unselected & Selected) white lettering vs jewel fills: **min `7.53:1`** — **ALL 10/10 AAA**
  - `cursor_target.png` light cream `#F0F8E0` vs Ally (`12.79:1` unsel / `8.45:1` sel) & Foe (`13.69:1` unsel / `9.64:1` sel) — **ALL AAA**
- **Atomic Triple-Sync (`81/81` independent copies, `nlink == 1`, 100% SHA-256 identical):**
  - `/home/antigravity/reuben12358/prismfall/graphics/UI/Battle/`
  - `/home/antigravity/reuben12358/prismfall/art/out/Graphics/UI/Battle/`
  - `/home/antigravity/pf_engine_run/game/Graphics/UI/Battle/`

## Visual Self-Audit Proof Sheet
- **Proof Sheet 259 (Live 512×384 Singles & Doubles Battle HUD Mocks, Live Message & Target Menu Mocks, Safari & Dock Cursors Before/After, All Icons/Overlays Before/After, All 10 `cursor_command` rows, and All 19 `cursor_fight` Type Buttons rendered with real `(10, r*46+34)` sampled move-name text):**
  `/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/35a0eb5b-dca3-4ebf-8927-6f6312c8e5f0/previews/259_ui_wave11_battle_hud_complete_proof.png` (`1356×1348`)

## Full 27-File Manifest & SHA-256 Hashes (`UI/Battle/`)

| # | File | Size | exact2x | semi | Description | SHA-256 |
|---:|---|---|---:|---:|---|---|
| 1 | `databox_normal.png` | `260×84` | `True` | `0` | Player Singles databox — Warm Ivory text plate, Sapphire-Navy & Burnished Brass bevels, centered golden `HP` badge + recessed HP & EXP troughs | `6181b28d0e659e97533876132cc8f93e7351b349c05edead850a80b388487d74` |
| 2 | `databox_normal_foe.png` | `260×62` | `True` | `0` | Foe Singles databox — Warm Ivory plate, Plum-Ruby & Burnished Brass foundation echoing Wave 10 Foe `ability_bar.png` + recessed HP casing | `7bdd4a1ce9dfc37416247e2694eb56bdb7a5e4672790bc367b13bf4c45e327bb` |
| 3 | `databox_thin.png` | `260×62` | `True` | `0` | Player Doubles/Triples compact databox — Sapphire-Navy + Brass foundation, Warm Ivory plate & exact HP trough | `6f99d49455fbf717abf718848eb1fde40d431fb119f179fa02c7982bbc132406` |
| 4 | `databox_thin_foe.png` | `260×62` | `True` | `0` | Foe Doubles/Triples compact databox — Plum-Ruby + Brass foundation, tactical ruby wing notch & exact HP trough | `5682eb34692f272a73baa7ab27079cdfff788dd2b8d1cec53da081f1b8f6d580` |
| 5 | `databox_safari.png` | `232×78` | `True` | `0` | Safari Zone counter box — Forest-Emerald Velmora expedition trim, Warm Ivory plate & jewel-crafted Safari Ball crest | `35362523e744527eaa81a603afe0bdfbfd14dabca9e4d6ad812d825a8eb5a903` |
| 6 | `overlay_command.png` | `512×96` | `True` | `0` | Left-half Velmora midnight-navy & double-bevel brass prompt plaque (`#FAF5E8` Ivory interior; right half transparent for 4 command buttons) | `58ffed4e6db6f249c75912fbc51d0fa12ce756befc07bb0bb0e1a4f03d38612c` |
| 7 | `overlay_fight.png` | `512×96` | `True` | `0` | 4 recessed machined midnight-navy move sockets + right Warm Ivory Type/PP plaque with brass filigree divider | `c77700165cee911826df9f1672dd805ad08ebb02d46d528779032a21b4afc398` |
| 8 | `overlay_message.png` | `512×96` | `True` | `0` | Full-width Velmora double-bevel midnight-navy & brass battle message box (`#FAF5E8` Warm Ivory interior, `7.34:1` AAA vs `#505058`) | `3ad3eeff7f5f210ae8a95274ee439d3347f615429017fa78a9df8209eff1fa0e` |
| 9 | `overlay_hp.png` | `96×18` | `True` | `0` | 3 jewel-bright HP bar rows (Emerald >50%, Burnished Amber ≤50%, Blazing Ruby ≤25%) with crisp `2px` top specular highlight | `423e13d4ae12d2fff43ce12a9cd8965824675d128a27068dfb5342575800ab33` |
| 10 | `overlay_exp.png` | `192×4` | `True` | `0` | Luminous Prism-Cyan (`2px` top specular) & Prism-Sapphire (`2px` core) EXP progress bar | `310101f77f71aab92118d674108a3775a99cfe6114ca8a5d41de4f36e2757aa9` |
| 11 | `overlay_lineup.png` | `440×8` | `True` | `0` | Tapered antiqued-brass party lineup rail with `32px`-spaced ball pedestal glints & midnight-navy tip accent | `021b4089aad4008eb8921d1ffa347fbb63e5d05e60b3cdbaf44babc18912a8d4` |
| 12 | `overlay_lv.png` | `22×14` | `True` | `0` | Razor-sharp Velmora navy-ink `#141C32` `Lv` glyph with tapered pointed `v` & warm parchment shadow (`15.53:1` AAA) | `a9333d8405c3e8693c69aba0abce0c2cba37e686de69fac9cbc45511d9e6be85` |
| 13 | `cursor_command.png` | `260×460` | `True` | `0` | `10 × 2` (`130×46`) jewel enamel command buttons (`FIGHT/POKéMON/BAG/RUN/CALL/BALL/ROCK/BAIT/BALL/CANCEL`) with blazing champagne-brass selected state (`>= 7.53:1` AAA) | `fcbc287ec5ee594173ac11fd47ad681998526978c8285b782bd7d1df3313ede9` |
| 14 | `cursor_fight.png` | `384×874` | `True` | `0` | `19 × 2` (`192×46`) type-coded move buttons aligned 1:1 with Wave 10 `types.png`, Warm Ivory label plates & verified `(10, r*46+34)` text sample (`>= 8.64:1` AAA all 19 types) | `87da946e91948baa96a9cf9642826163f3826b79905109f65eefa78b56e95487` |
| 15 | `cursor_mega.png` | `150×92` | `True` | `0` | `2 × 150×46` docked Mega Evolution `ACTION` tabs (dormant midnight-navy vs awakened emerald-prism & gold) with swirling prismatic Mega Orb | `ae4566ec01e2ffa876bea47541f7ab35dc5b29fcaf30a6a7b007a7383c54951a` |
| 16 | `cursor_shift.png` | `196×46` | `True` | `0` | Docked Triples `SHIFT` | `SPECIAL` tab in Velmora navy, burnished brass, amber badge & recessed obsidian keycap | `e455bc3e0eb09ffd332e9157f5f4e79dad08bd90147dd0aa0301d2f841de15d1` |
| 17 | `cursor_target.png` | `472×276` | `True` | `0` | `6 × 2` (`236×46` / `170×46`) Empty, Royal Sapphire Ally & Garnet-Plum Foe target plates with targeting reticle pips (`8.45:1`–`13.69:1` AAA vs `#F0F8E0`) | `a999f97031dbb62eb2e5a6a035e8a854d2b31646fc445e444938819e1fb8197b` |
| 18 | `icon_ball.png` | `30×30` | `True` | `0` | Healthy lineup jewel ruby & warm-ivory Poké Ball with gilded brass center clasp | `11b3dff7a14f384b815bfa6743fbceebfd41c95d35c5bb2a649350acd7a0aebd` |
| 19 | `icon_ball_empty.png` | `30×30` | `True` | `0` | Recessed antiqued-bronze hollow ring medallion for empty party slots | `9c56357b2b47a6c31f0902f097879df9d92326485ab5c778ac6eaca93d280f7e` |
| 20 | `icon_ball_faint.png` | `30×30` | `True` | `0` | Muted cool midnight-slate Poké Ball clearly indicating fainted party members | `e87dea27ae1bb0446e71019fa76661ae7e97c02b64511ceefb6727e86b0db0f2` |
| 21 | `icon_ball_status.png` | `30×30` | `True` | `0` | Amethyst-violet dome & amber-gold lower hemisphere warning Poké Ball for statused party members | `64c0ed49d518dad4a9cdd9e5c1519ec6923223849d66aa335498b8d7072a9608` |
| 22 | `icon_mega.png` | `14×22` | `True` | `0` | Radiant unbroken prismatic rainbow DNA helix with crisp `#070B16` ink contour | `3cc8029f33fd40eb36e30f6edf12533b70a655e66b419090518bc528b23d4137` |
| 23 | `icon_numbers.png` | `176×14` | `True` | `0` | `11 × 16×14` (`0–9` & `/`) crisp Velmora navy-ink `#141C32` HP & Level numerals with warm parchment emboss (`15.53:1` AAA) | `068b2ffda31ad115d8684984c0c252d0da877998d055099f2373f71ca3fc52b8` |
| 24 | `icon_own.png` | `14×14` | `True` | `0` | Miniature gilded ruby-and-ivory Poké Ball caught species emblem | `5a41cd8c111082229a989cfdfa4094d64fdbfdf5c6161e733ab72dd9f820396b` |
| 25 | `icon_primal_Groudon.png` | `32×32` | `True` | `0` | Crisp opaque (`semi=0`) molten-ruby & burnished-brass crest medallion with incandescent golden `Ω` (Omega) | `83594f5fff99ff44e41b4333266c344270913e65ccb880ff6b7e5b5ab69b1a73` |
| 26 | `icon_primal_Kyogre.png` | `32×32` | `True` | `0` | Crisp opaque (`semi=0`) abyssal-sapphire & burnished-brass crest medallion with luminous ice-cyan `α` (Alpha) | `394144a42f22248c8a40d7caa7b56cec8022686e84af90ee4f07ae4db926d879` |
| 27 | `judgment.png` | `96×32` | `True` | `0` | `3 × 32×32` Battle Arena referee icons: beveled Ruby-Gold `○` (Win), Steel-Slate `×` (Loss) & Velmora Sapphire `△` (Draw) | `857bb4598520489f1f79a51a41eed7853760c50c1444c94bcdbb8ecedec7fa08` |
