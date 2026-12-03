# Core UI Wave 8 Finale — Velmora PC Box Wallpapers 16–39 & Gale Post Mail Stationery (36 PNGs)

## Summary
- **Completion Milestone:** Achieves **100% (`40/40`) bespoke Velmora PC Storage Box Wallpapers** (`box_0.png`–`box_39.png`) and **100% (`12/12`) bespoke Velmora Gale Post Mail Stationery themes** (`mail_*.png`), harmonized pixel-for-pixel with Wave 7 (`box_0..15.png`) and the Velmora Prism-Cobalt & Brushed-Brass UI system.
- **Files Produced:** **36 PNGs** (`24` PC Storage Box Wallpapers + `12` Gale Post Mail Stationery cards).
- **Zero Regressions:** All `16/16` Wave 7 PC Boxes (`box_0.png`–`box_15.png`) verified untouched across all 3 roots via SHA-256 baseline match.
- **Pixel & Contrast QA:**
  - **Dimension Parity:** `36/36` exact W×H match vs stock (`324×296` for `box_16..39.png`, `512×384` for `mail_*.png`).
  - **Crisp 2× Pixel Integrity:** `36/36` `exact2x=True`, `36/36` `semi=0`.
  - **Wave 7 Chrome & Alpha Parity:** `24/24` boxes share 100% pixel-identical Velmora chrome frame, brushed-brass `< >` arrows, corner studs, and transparent alpha cutout (`3,240` transparent px) with `box_0..15.png`.
  - **WCAG AAA Box Header Contrast (`>= 9:1` vs Essentials white `#F8F8F8`):** `24/24` pass BOTH full header (`9.66:1`–`14.64:1`) AND title text band (`mean 13.95:1`–`17.05:1`, `worst-pixel 10.02:1`–`15.21:1`).
  - **Gale Post Mail Ink Readability (`isDarkBackground == false`, Essentials dark ink `#505058`):** `12/12` pass BOTH message area `Rect(48,48,416,224)` (`essLum 243.3–248.0`, WCAG AAA `7.22:1`–`7.53:1`) AND sender plate `Rect(336,322,144,32)` (`essLum 243.1–247.8`, WCAG AAA `7.21:1`–`7.50:1`), with 3 bespoke Pokémon icon stamp/medallion sockets aligned to Essentials' `(64,288)`, `(144,288)`, `(224,288)` coordinates.
- **Atomic Triple-Sync (`108/108` copies, `nlink == 1`, 100% SHA-256 identical):**
  - `/home/antigravity/reuben12358/prismfall/graphics/UI/{Storage,Mail}/`
  - `/home/antigravity/reuben12358/prismfall/art/out/Graphics/UI/{Storage,Mail}/`
  - `/home/antigravity/pf_engine_run/game/Graphics/UI/{Storage,Mail}/`

## Visual Self-Audit Proof Sheets
- **Proof Sheet 254a (All 24 PC Boxes 16–39 w/ Essentials white titles & sample sprites):** `/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/35a0eb5b-dca3-4ebf-8927-6f6312c8e5f0/previews/254a_ui_wave8_velmora_boxes_16_to_39_proof.png` (`1352×954`)
- **Proof Sheet 254b (All 12 Gale Post Mail cards w/ Essentials dark ink message, sender & 3 icons):** `/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/35a0eb5b-dca3-4ebf-8927-6f6312c8e5f0/previews/254b_ui_wave8_galepost_mail_12_proof.png` (`1340×856`)

## Manifest 1 — 24 Velmora Regional, Field & Legendary PC Box Wallpapers (`UI/Storage/box_16..39.png`)

| File | Theme | Size | exact2x | semi | Header Mean CR | Title Mean CR | Title Min CR | SHA-256 |
|---|---|---|---:|---:|---:|---:|---:|---|
| `Storage/box_16.png` | Saltmere Harbor | `324×296` | `True` | `0` | `11.01:1` | `14.68:1` | `13.03:1` | `b2bcaa840ea5a17c7fcdf98df898640e892e3e13c0006594bf81a15f4f9ae182` |
| `Storage/box_17.png` | Loomhouse Silkwood | `324×296` | `True` | `0` | `11.06:1` | `15.69:1` | `13.45:1` | `04b1cd67d9bfeed372f431626edf45d5d86eb022d2e8da61975c83fd2e476a5b` |
| `Storage/box_18.png` | Lumen Neon Grid | `324×296` | `True` | `0` | `11.18:1` | `16.57:1` | `14.29:1` | `b6b2a8889ba27cdaae5209548d28be19db826442b06f22b7bef98b910d6753b9` |
| `Storage/box_19.png` | Glass Dunes | `324×296` | `True` | `0` | `10.91:1` | `14.15:1` | `11.33:1` | `922fc0a0f8736179839e748e31df9bda4579a6eb3963172993e53ac2f2fbe114` |
| `Storage/box_20.png` | Mirefen Lanterns | `324×296` | `True` | `0` | `13.19:1` | `13.95:1` | `11.15:1` | `4823fce93136c0b0d2101c3e9e211025101975a1fc85cff05fd229bbba466e7f` |
| `Storage/box_21.png` | Cindervault Forge | `324×296` | `True` | `0` | `11.29:1` | `16.46:1` | `14.44:1` | `755181ce16feb6d958685ff12da034faab9af049204cd00dade63bb610653e25` |
| `Storage/box_22.png` | Ironreach Conclave | `324×296` | `True` | `0` | `11.41:1` | `14.31:1` | `11.64:1` | `494690d088299b08308aa89ca1ffa66cfb32e6008438159ecd801dc485428be8` |
| `Storage/box_23.png` | Verdance Bride Tree | `324×296` | `True` | `0` | `11.80:1` | `15.75:1` | `13.73:1` | `cbbcb7390e4c40d9d1cede093c682ff8a086f24253c5ad1b668f5794c2660946` |
| `Storage/box_24.png` | Rimeholt Whalebone | `324×296` | `True` | `0` | `10.74:1` | `15.75:1` | `13.24:1` | `f21ddb92ca9c9a906f56e894ef3d9ef32ee397f508cb713f83de4d54e92cb209` |
| `Storage/box_25.png` | Skyreach Cloudstair | `324×296` | `True` | `0` | `9.66:1` | `14.03:1` | `10.69:1` | `c921d15b4956aa8a390c26d80e4d00d26922aba64f5114da8336064477a5a4e2` |
| `Storage/box_26.png` | Lucent Mindscape | `324×296` | `True` | `0` | `11.33:1` | `16.65:1` | `14.53:1` | `909a83a64ace2cd2de9f7384a418aaefe03ee9de9ad1b2b57d7d672a5ba1dc84` |
| `Storage/box_27.png` | Cragholm Geodes | `324×296` | `True` | `0` | `9.99:1` | `14.88:1` | `12.49:1` | `128ae1aab6498c4ee80a548f2651e74bb767c072208c0e313f673ea26b54dc0d` |
| `Storage/box_28.png` | Gravenmoor Cathedral | `324×296` | `True` | `0` | `13.10:1` | `15.59:1` | `12.89:1` | `24b6d7a1a22da2930ce71e5a681029353ff077cae7282b2b657addb2cbb5d11c` |
| `Storage/box_29.png` | Cogsworth Clockwork | `324×296` | `True` | `0` | `10.68:1` | `16.03:1` | `14.02:1` | `e96ed2a76d41180a67c5ed53e4385dd574252517420b623f2a63bcb7372c27e7` |
| `Storage/box_30.png` | Underveil Cavern | `324×296` | `True` | `0` | `12.44:1` | `15.32:1` | `10.02:1` | `dfc7a624da9c55236f654c01ffe4d12fee1eccb859d1f94f798a8009d5fb7526` |
| `Storage/box_31.png` | Gloaming Dusk | `324×296` | `True` | `0` | `14.64:1` | `15.36:1` | `12.70:1` | `5c72e37af8c42fbf74b6cf1a12f7073d127af878296f7dff4ab042835aeb4d09` |
| `Storage/box_32.png` | Wyrmrest Caldera | `324×296` | `True` | `0` | `13.10:1` | `15.77:1` | `12.74:1` | `674aa562f05c72387ae216df4ab1dce3836882a2a5e39b0cf2f62e900dc1122a` |
| `Storage/box_33.png` | Crownhaven Palace | `324×296` | `True` | `0` | `10.03:1` | `14.59:1` | `11.75:1` | `9abfc358f6237744fca257f7ccc0a0c3e433210b1efc2800922bfe317bf54247` |
| `Storage/box_34.png` | Aurelia Drowned Crown | `324×296` | `True` | `0` | `10.44:1` | `14.00:1` | `10.99:1` | `6076cce5cd56c16d61ea931d0617fa01da5ed9fec4dc66130bc30a4213622263` |
| `Storage/box_35.png` | Primal Sea (Kyogre) | `324×296` | `True` | `0` | `9.80:1` | `16.14:1` | `13.31:1` | `b2d2be5bb13a4b7b3f00f9462d9c523397cf927058449c15cb3e39ba5ea4b6ed` |
| `Storage/box_36.png` | Undersands Magma (Groudon) | `324×296` | `True` | `0` | `13.28:1` | `17.05:1` | `14.42:1` | `c0d46515ab208aa58782088fa2e7a9f273a95df2957431456730ea6e6a374e29` |
| `Storage/box_37.png` | Distortion Core (Giratina) | `324×296` | `True` | `0` | `14.14:1` | `16.99:1` | `15.21:1` | `293a1e44d9475fb290046c8ab6733882e2874545e4065d58849f97870364af27` |
| `Storage/box_38.png` | Eighteen Plates (Arceus) | `324×296` | `True` | `0` | `10.28:1` | `16.61:1` | `14.51:1` | `189cc8214a93213f7093b94c60411170c503940b3e42f518e966aebe1b58a55d` |
| `Storage/box_39.png` | Gilded Sovereign (Ruin / Fallmorn) | `324×296` | `True` | `0` | `10.00:1` | `16.75:1` | `14.88:1` | `8db0d5857349450cbf5985a10f6f7fe5701638f767618e782da6ac80fd298e88` |

## Manifest 2 — 12 Bespoke Velmora Gale Post Mail Stationery Themes (`UI/Mail/mail_*.png`)

| File | Theme | Size | exact2x | semi | Msg essLum | Snd essLum | Msg Ink CR | Snd Ink CR | SHA-256 |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| `Mail/mail_AIRMAIL.png` | Skyreach Gale Post | `512×384` | `True` | `0` | `248.0` | `247.3` | `7.53:1` | `7.50:1` | `cfa0b60a0977d1983b2529dcc9b9bdf0493801e3436c397c62e7c840277dc0c1` |
| `Mail/mail_BLOOMMAIL.png` | Verdance Sakura & Briar-Gold | `512×384` | `True` | `0` | `246.8` | `247.3` | `7.41:1` | `7.43:1` | `a6644229cacb736fc4366a07c5607af08b2350accc532626b576699801f45dc2` |
| `Mail/mail_BRICKMAIL.png` | Cragholm Carved Basalt | `512×384` | `True` | `0` | `243.3` | `243.1` | `7.23:1` | `7.22:1` | `301ff2e44ea35c1c7810aa3743dc1c90cdd7050ca2a6f28119729f1bcee9cd0f` |
| `Mail/mail_BUBBLEMAIL.png` | Saltmere Sea-Glass & Rope | `512×384` | `True` | `0` | `246.8` | `246.4` | `7.50:1` | `7.48:1` | `21b8b7491a9fc3556e3e46fe43c461d37bc862a792fe0036089d3ec7732a4e26` |
| `Mail/mail_FLAMEMAIL.png` | Ashkaar Dragonscale Crimson | `512×384` | `True` | `0` | `246.6` | `246.5` | `7.43:1` | `7.43:1` | `6bff04510866481668fa2aa3441d249c167fe890c8a102a81e3e41eb9ba81e39` |
| `Mail/mail_GRASSMAIL.png` | Briarwick Meadow Filigree | `512×384` | `True` | `0` | `245.6` | `245.6` | `7.43:1` | `7.44:1` | `c1dc27d11d2414efc546dfa6a37cf04cf49fa196172b2527b0b137f67f8285d6` |
| `Mail/mail_HEARTMAIL.png` | Crownhaven Royal Velvet | `512×384` | `True` | `0` | `245.9` | `245.8` | `7.32:1` | `7.33:1` | `ca0737de7348b8de1facd01056dc468ede846ff60208c3f647b9b97891bf6124` |
| `Mail/mail_MOSAICMAIL.png` | Prism Arena 18-Color Mosaic | `512×384` | `True` | `0` | `247.8` | `247.8` | `7.49:1` | `7.50:1` | `e07b0b09d0af8b0b6a9e6371b141b2e6a2e3828741111170af40fcc6021f21e6` |
| `Mail/mail_SNOWMAIL.png` | Rimeholt Frost-Crystal Lace | `512×384` | `True` | `0` | `247.0` | `246.9` | `7.49:1` | `7.48:1` | `df4115938cea29a6dc9ab575c8ad8477c670c83b8fcbcf44d55be1ea74d94a22` |
| `Mail/mail_SPACEMAIL.png` | Antumbra Starlight Astrolabe | `512×384` | `True` | `0` | `243.5` | `243.3` | `7.22:1` | `7.21:1` | `f153663dcd6da7961a10f0461a99748bdbc55657cb3e1b7c0796667c17563e70` |
| `Mail/mail_STEELMAIL.png` | Cogsworth Riveted Brass-Gear | `512×384` | `True` | `0` | `244.5` | `244.3` | `7.31:1` | `7.31:1` | `d8b063c489b1cd0c2728d87116ddb85f8b65bf0721dcdde4239e822a6d5e0600` |
| `Mail/mail_TUNNELMAIL.png` | Nadir Quarry Arch & Crystal | `512×384` | `True` | `0` | `244.3` | `244.1` | `7.29:1` | `7.28:1` | `62574fecd637efade0a536038f07afc13db720bfb1b6dea0fcbde0574bc3c035` |
