# Core UI Wave 10 — Lumen Arcade Slot Machine (`16/16`) & Global Core Gameplay Icon Suite (`6/6`) = `22` PNGs

## Summary
- **Completion Milestone:** Reskins all **16 `UI/Slot Machine/` PNGs** into the **Lumen City Arcade Prism-Slots** royal midnight-navy, antiqued-brass, warm-ivory, and jewel palette (harmonized pixel-for-pixel with Wave 9's Voltorb Flip Lumen Arcade suite) and upgrades all **6 Global Core Gameplay Icon Suite PNGs** (`types.png`, `category.png`, `statuses.png`, `Battle/icon_statuses.png`, `shiny.png`, `Battle/ability_bar.png`) seen across every Summary, Pokédex, Bag, Party, Storage, and Battle screen.
- **Files Produced:** **22 PNGs** (`66/66` atomic triple-synced independent copies, `nlink == 1`).
- **Zero Collateral Edits:** All previously completed Waves 1–9 UI suites (`Voltorb Flip/`, `Triple Triad/`, `Mining/`, `Tile Puzzle/`, `Summary/`, `Pokedex/`, `Bag/`, `Storage/`, `Trainer Card/`, `Town Map/`, `EBDX/`, etc.) remain 100% untouched.

## Pixel, Engine Coordinate, Row-Order & WCAG Contrast QA
- **Exact Dimension & Grid Parity:** `22/22` exact `(W×H)` match vs stock Essentials v21.1 PNGs; `22/22` `mode='RGBA'`; `22/22` `exact2x=True`; `21/22` `semi=0` (`Slot Machine/ReelOverlay.png` preserves intentional smooth cylindrical glass alpha shading matching stock `64×144` overlay behavior).
- **Essentials `Minigame_SlotMachine.rb` Parity (`16/16`):**
  - `bg.png` locks pixel-for-pixel to reel viewports (`(64,112)`, `(144,112)`, `(224,112)` each `64×144`), unpressed/pressed tactile stop button sockets (`(68,260)`, `(148,260)`, `(228,260)` each `56×56`), lamp diffusers (`(16,32)` & mirrored `(240,32)` each `96×26`), unlit/lit payline badges (`(2,170)`, `(2,122)`, `(2,218)`, `(2,82)`), score wells (`(360,66)` & `(438,66)` each `70×22`), and right-side LED monitor (`(358,96)` `152×208`).
  - `images.png` (`8 × 64×48`) matches the exact Ruby payout table and bottom ivory payout legend: `0=Cherry (2/4)`, `1=Magnemite (8)`, `2=Shellder (8)`, `3=Pikachu (15)`, `4=Psyduck (15)`, `5=Ruby 7 (300/90)`, `6=Sapphire 7 (300/90)`, `7=REPLAY (Free Spin)`.
  - `button.png` (`56×56`, previously empty/blank in stock Essentials) now renders a crisp depressed emerald-lit brass stop button that clicks cleanly into the raised ruby-brass sockets on `bg.png` when reels lock.
  - `press.png` preserves exact transparent upper half (`y=0..115`) so `INSERT` + D-pad from `window1` stays unobstructed while the pulsing Spin Ring overlays `y=116..207`; `bonus.png` (`304×104`, `REG BONUS` / `BIG BONUS`) overlays only the top half of `win.png` (`y=0..103`) leaving the flashing Prism Poké Ball visible below.
- **Global Core Icon Row-Order Verification (`6/6`):**
  - `types.png` (`64×532`, `19 × 28px`) verified against both stock `types.png` and `PBS/types.txt`: `0:Normal`, `1:Fighting`, `2:Flying`, `3:Poison`, `4:Ground`, `5:Rock`, `6:Bug`, `7:Ghost`, `8:Steel`, `9:??? (QMarks)`, `10:Fire`, `11:Water`, `12:Grass`, `13:Electric`, `14:Psychic`, `15:Ice`, `16:Dragon`, `17:Dark`, `18:Fairy`.
  - `category.png` (`64×84`, `3 × 28px`) verified against stock & Essentials: `0:Physical`, `1:Special`, `2:Status`.
  - `statuses.png` (`44×112`, `7 × 16px`) verified against stock & `Status.rb`: `0:SLP`, `1:PSN`, `2:BRN`, `3:PAR`, `4:FRZ`, `5:FNT`, `6:PKRS`.
  - `Battle/icon_statuses.png` (`44×96`, `6 × 16px`) verified against stock & `Status.rb`: `0:SLP`, `1:PSN`, `2:BRN`, `3:PAR`, `4:FRZ`, `5:TOX` (Badly Poisoned).
  - `Battle/ability_bar.png` (`256×128`, `2 × 64px`) verified against `Battle::Scene::AbilitySplashBar`: top half `y=0..63` Player (side 0, left-aligned, Sapphire-Navy + Double-Bevel Brass), bottom half `y=64..127` Foe (side 1, right-aligned mirror, Plum-Ruby-Navy + Double-Bevel Brass), matching exact stock sloped ribbon footprint (`dy=26..63`).
- **WCAG Contrast Audit:**
  - Slot `numbers.png` (`#FFF6C0`) vs LED cavity (`#070B16`): **`17.97:1`**
  - Slot bottom payout table numerals (`#141C32`) vs warm ivory (`#F8F3E8`): **`15.28:1`**
  - Slot `CREDIT` / `PAYOUT` headers (`#FAE8AC`) vs navy plaque (`#0E1834`): **`14.35:1`**
  - Slot LED dot-matrix banners (`#FFD656` / `#FFF6C0`) vs LED substrate (`#070B16`): **`14.04:1`–`17.97:1`**
  - `Battle/ability_bar.png` Essentials white text `:outline` (`#F8F8F8`) vs Player Navy (`#122042`): **`15.08:1`**, vs Foe Plum-Navy (`#221230`): **`16.52:1`**
  - `types.png` white lettering vs jewel plate body across **all 19/19 types**: **`>= 7.21:1`** (strict minimum: `ICE`, reinforced by crisp vertical dark contour shadow)
  - `statuses.png` & `Battle/icon_statuses.png` lettering vs jewel body across **all 8 badges**: **`>= 7.13:1`** (strict minimum: `PAR`)
- **Atomic Triple-Sync (`66/66` independent copies, `nlink == 1`, 100% SHA-256 identical):**
  - `/home/antigravity/reuben12358/prismfall/graphics/UI/`
  - `/home/antigravity/reuben12358/prismfall/art/out/Graphics/UI/`
  - `/home/antigravity/pf_engine_run/game/Graphics/UI/`

## Visual Self-Audit Proof Sheet
- **Proof Sheet 258 (Live Slot Machine Big Win & Idle/Wager mocks + Marquee/Sprite strips + Side-by-side Before vs After of all 19 types, 3 categories, 7+6 statuses, shiny star on dark/ivory, and live Player/Foe ability bar callouts):**
  `/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/35a0eb5b-dca3-4ebf-8927-6f6312c8e5f0/previews/258_ui_wave10_slotmachine_and_global_icons_proof.png` (`1352×1236`)

## Full 22-File Manifest & SHA-256 Hashes

### Part A — `UI/Slot Machine/` (Lumen City Arcade Prism-Slots, `16/16`)

| # | File | Size | exact2x | semi | Description | SHA-256 |
|---:|---|---|---:|---:|---|---|
| 1 | `Slot Machine/bg.png` | `512×384` | `True` | `0` | Midnight-navy & antiqued-brass Lumen Arcade 3-reel cabinet, Art-Deco crown, lamp housings, unlit payline ovals, raised ruby stop buttons, LED wells & warm ivory payout legend | `f323b5659fc380b5128fef25a272fd3dd4084025057dac7750ffd9e51d8e625f` |
| 2 | `Slot Machine/ReelOverlay.png` | `64×144` | `True` | `3680` | Smooth cool midnight-navy cylindrical drum shadow gradient + delicate upper champagne glass specular reflection | `f308f8d8269c388754e32cf08fd497ba310a21147cfbafa683ca3efbc59f44a6` |
| 3 | `Slot Machine/images.png` | `512×48` | `True` | `0` | `8 × 64×48` porcelain-strip symbols: Ruby Cherries, Metallic Magnemite, Amethyst Shellder, Pikachu, Psyduck, Ruby `7`, Sapphire `7`, Gilded Prism `REPLAY` | `84a3109f75ae515b6143ee873490d6d065fdbb2dbe72d077da3ae406f096c66d` |
| 4 | `Slot Machine/numbers.png` | `140×22` | `True` | `0` | `10 × 14×22` (`0–9`) blazing champagne-gold 7-segment arcade numerals (`17.97:1` contrast vs dark LED cavity) | `3620c91ab155a65112b2a98187bfa10486619a6c08a3356f5112a4963290b98c` |
| 5 | `Slot Machine/lights.png` | `96×104` | `True` | `0` | `4 × 96×26` chasing ruby/amber/champagne faceted prism marquee lamps in exact trapezoidal brass bezel | `2fe4aa3417661e974c792a0f8bf12ce2a2bbfec8b5afbec57f822a115ca806ed` |
| 6 | `Slot Machine/button.png` | `56×56` | `True` | `0` | Depressed emerald-illuminated brass-collar locked stop button aligned 100% with `bg.png` unpressed ruby sockets | `955fe065a7e58be417aed70fb5da27ea3cd1196c8ad9909ae90c98ec82c84f99` |
| 7 | `Slot Machine/insert.png` | `304×208` | `True` | `0` | `2 × 152×208` chunky LED dot-matrix `INSERT` marquee + animated emerald-tipped D-pad Down indicator | `b70f6b9957303a750e18b838e1399a06af2aeb154287c30844bacc6b8249c561` |
| 8 | `Slot Machine/press.png` | `304×208` | `True` | `0` | `2 × 152×208` transparent-top (`y=0..115`) overlay + pulsing emerald-and-gold Spin/Confirm button ring | `8fede2ad8f904b7c64ce82fd8f97ddfb94152542d3e234e2b940be8a8dcb49d1` |
| 9 | `Slot Machine/stop.png` | `608×208` | `True` | `0` | `4 × 152×208` blazing ruby-gold `STOP` marquee, pulsing bullseye & 4-frame rotating LED Poké Ball | `623b7429b1d1a21d09d53cef157060ce17c5ec5547868a4b49a0970e01d9b9a4` |
| 10 | `Slot Machine/win.png` | `608×208` | `True` | `0` | `4 × 152×208` sparkling gold `WIN!` celebration + radiant flashing Prism Poké Ball in lower half | `bf10c784ccf84910a7538cc8e6f8a89b038d2f07645c252771535b4f1885933b` |
| 11 | `Slot Machine/lose.png` | `304×208` | `True` | `0` | `2 × 152×208` cool sapphire-steel `LOSE` LED banner + fading fractured prism burst | `1c34ecda1e037c8c6b0bfa8b6e9049e191f9a2760c31d55b6fea6a990f223f2c` |
| 12 | `Slot Machine/bonus.png` | `304×104` | `True` | `0` | `2 × 152×104` upper-half bonus overlay: Frame 0 Sapphire-Gold `REG BONUS`, Frame 1 Ruby-Champagne `BIG BONUS` | `2da7fb3b1d3078f1ef377baaa5c9c26207430e2f6780f9877eac4da4e877f5cb` |
| 13 | `Slot Machine/line1.png` | `348×28` | `True` | `0` | Lit Sapphire-Cyan & Brass `1` center-row payline ovals + luminous pillar connector bars | `543dc9b2e8b1101a9bc0e257cf76018b383be14728ae87cc70e9748f794a42dd` |
| 14 | `Slot Machine/line2.png` | `348×28` | `True` | `0` | Lit Amber-Gold & Brass `2` top/bottom-row payline ovals + luminous pillar connector bars | `6cc9d9da20b2afab8a7974737dc93a553cfbf4e3403ad8ee8c3dc5d89de68138` |
| 15 | `Slot Machine/line3a.png` | `348×204` | `True` | `0` | Lit Emerald-Prism & Brass `3` TL→BR diagonal payline ovals + crisp diagonal pillar laser dashes | `1399f72c54d81bd2fd2b60a2832445b6288b06779660e0066bf0e779c19cf5e6` |
| 16 | `Slot Machine/line3b.png` | `348×204` | `True` | `0` | Lit Emerald-Prism & Brass `3` BL→TR mirrored diagonal payline ovals + crisp diagonal pillar laser dashes | `60be50b35822aaee4e3ecfd42ac49539c34f624acd893be4cbb37504794c67f0` |

### Part B — Core Global Gameplay Icon Suite (`6/6`)

| # | File | Size | exact2x | semi | Description | SHA-256 |
|---:|---|---|---:|---:|---|---|
| 17 | `types.png` | `64×532` | `True` | `0` | `19 × 64×28` Gen 5 Velmora beveled jewel type plates (`r00..r18`), custom mini left type emblems, shadowed white lettering (`>= 7.21:1` AAA contrast, `>= 2px` 2× right inner-bevel clearance across all 19 types) | `bf34f3cd83101a6007bffc77d7b3982c48375c808097c2a1a6bac3a154e4302b` |
| 18 | `category.png` | `64×84` | `True` | `0` | `3 × 64×28` beveled jewel plates: Physical (crimson-gold starburst), Special (indigo-cyan concentric rings), Status (silver-slate balanced Yin-Yang orb) | `f1105f39f8b8e51eeea0b2a9017f109ad4b2bcfaab65b569c59537d58bd18103` |
| 19 | `statuses.png` | `44×112` | `True` | `0` | `7 × 44×16` beveled Velmora jewel status pills (`SLP, PSN, BRN, PAR, FRZ, FNT, PKRS`, `>= 7.13:1` AAA contrast) | `baacc23e47a4e4bb2b51ae5ed89bdc76662ed4dd0680b223ea72fcab5157bda9` |
| 20 | `Battle/icon_statuses.png` | `44×96` | `True` | `0` | `6 × 44×16` battle status jewel pills (`SLP, PSN, BRN, PAR, FRZ, TOX` venomous dark-plum/neon-orchid Toxic badge) | `96fbe463ebde0c86cb4277947b1031c92021e617e3e1a9cdc89cf36a52366f8f` |
| 21 | `shiny.png` | `14×16` | `True` | `0` | Gleaming golden-white 4-point Velmora prism star with dark navy contour popping cleanly on both ivory and dark navy UI | `03e76df32d8d4306b6c3ad442b7c367d4bd8b03f018c3bc6a08b8355d2723f13` |
| 22 | `Battle/ability_bar.png` | `256×128` | `True` | `0` | Smooth double-bevel antiqued-brass & Velvet-Navy callout ribbons (Player Sapphire-Navy top / Foe Plum-Ruby-Navy bottom; `15.08:1`–`16.52:1` vs Essentials white text `:outline`) | `1f0e5ead80d2addc28af2ab012c7f3995cb106a3f580d15435f1f71b6b6e1bb3` |
