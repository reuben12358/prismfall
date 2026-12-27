# Pokémon Prismfall — Official Community & Channels Launch Kit

This kit sets up **all official community channels** for Pokémon Prismfall cleanly and consistently across Discord, GitHub Discussions, Bluesky/X, YouTube, and Pokémon fangame forums (PokéCommunity / Eevee Expo / Reddit `r/PokemonRMXP`).

> **Live Today (Already Configured):**
> - **Official Flagship Website:** https://prismfall.cloud.run
> - **Chapter 1 Browser Demo:** https://prismfall-game.cloud.run
> - **GitHub Discussions (Official Forum & Devblog):** https://github.com/reuben12358/prismfall/discussions
> - **Issue & Bug Tracker:** https://github.com/reuben12358/prismfall/issues
> - **Live Companion Save Vault & Bug Portal:** https://prismfall.cloud.run/hub
>
> **30-Second Manual Sign-In Step (Discord / Bluesky / YouTube / PokéCommunity):**
> Platforms that require your personal account login, 2FA, or CAPTCHA cannot be created remotely from a cloud VM. Once you create the Discord server below and copy your permanent invite link (`discord.gg/...`), paste it into `prismfall-hub/data/community-links.json` (or tell your agent in chat) and it goes live in the top navbar of `https://prismfall.cloud.run` within 30 seconds.

---

## 1. Official Discord Server Architecture (`Pokémon Prismfall`)

### Server Identity
- **Server Name:** `Pokémon Prismfall`
- **Icon:** Use `graphics/Titles/prismfall_logo.png` (or our Velmoran Prism Crest icon).
- **Banner:** `graphics/Panoramas/pano_crownhaven_horizon.png` (or `pano_saltmere_cliffs.png`).
- **Invite Link Settings:** Set **Expire After: Never**, **Max Uses: No limit** on `#welcome`.

### Roles (Top to Bottom)
1. **`Creator / Lead`** (`#E7C268` Velmora Gold) — Reuben
2. **`Dev Team / Contributors`** (`#5CE1E6` Prism Cyan) — Moderators & collaborators
3. **`Playtester`** (`#4ADE80` Emerald) — Self-assignable / earned via bug reports
4. **`Act I Cleared`** (`#A78BFA` Amethyst) — Optional milestone role
5. **`Velmora Trainer`** (default member)

### Channel Layout (Clean, Focused, Spoiler-Safe)

#### `✦ WELCOME & INFO` (Read-only for members)
- `#welcome-and-rules` — Rules, links, spoiler etiquette
- `#announcements` — Releases, Chapter updates, devblog highlights (Announcement Channel)
- `#downloads-and-play` — Direct links to `prismfall.cloud.run`, `prismfall-game.cloud.run`, offline install + `Game.rxdata` transfer instructions
- `#faq` — Controls, Gen 1–9 starters, level caps, save locations, troubleshooting

#### `✦ COMMUNITY`
- `#general` — Everyday hangout & Pokémon Prismfall chat (strictly **spoiler-free**!)
- `#act-1-chat` — Chapter 1 / Act I discussion (Ferrow's Landing → Lumen City)
- `#teams-and-screenshots` — Show off your starter, Velmoran regional forms, and shiny finds
- `#field-and-strategy` — Team building, Warden tactics, Hard Mode strategies, PrismNav radar chains
- `#fan-art-and-music` — Community art, music, and sprite appreciation

#### `✦ SPOILERS (OPT-IN / THREAD-GATED)`
- `#story-spoilers` — Acts II–V story, choices, routes, and theories (require `||spoiler tags||` for late-game reveals)
- `#postgame-and-secrets` — Hidden areas, optional trials, and endgame challenges

#### `✦ SUPPORT & FEEDBACK`
- `#bug-reports` *(Forum Channel)* — Tags: `Map / Pathing`, `Battle / Field`, `Story / Dialogue`, `UI`, `Audio`, `Browser Demo`, `Save Transfer`, `Fixed`
- `#suggestions` *(Forum Channel)* — QoL ideas, balance feedback, accessibility requests
- `#save-help` — Help transferring `Game.rxdata` from the Chapter 1 browser demo to desktop

---

## 2. Ready-to-Paste Discord `#welcome-and-rules` Copy

```markdown
# ✦ Welcome to Pokémon Prismfall!

Step into **Velmora**—five uneasy kingdoms bound by seventeen ancient Plates, tactical Gen 5 battles, custom Field Effects, 28 original Velmoran Regional Forms, and branching choices that shape your road.

**Official Links**
- **Website & Offline Downloads:** https://prismfall.cloud.run
- **Play Chapter 1 Free in Browser:** https://prismfall-game.cloud.run
- **GitHub Discussions & Bug Tracker:** https://github.com/reuben12358/prismfall/discussions

**Server Rules**
1. **Be respectful.** Critique the game honestly—never attack people.
2. **Protect newcomers from spoilers.** Keep `#general` spoiler-free; discuss Chapter 1 in `#act-1-chat` and Acts II–V in `#story-spoilers` using `||spoiler tags||`.
3. **No piracy or ROM sharing.** Pokémon Prismfall is a free, standalone non-profit fangame built with Pokémon Essentials.
4. **Use `#bug-reports` for issues.** Include your map/chapter, whether you played in browser or offline, and a screenshot or `Game.rxdata` if possible.
```

---

## 3. Ready-to-Paste Fangame Showcase Thread (PokéCommunity / Eevee Expo / `r/PokemonRMXP`)

```markdown
# Pokémon Prismfall — Chapter 1 Playable in Browser + Full Offline Edition

**Website:** https://prismfall.cloud.run
**Play Chapter 1 in Browser (No Install):** https://prismfall-game.cloud.run

### Welcome to Velmora
Five kingdoms—**Elowen, Zenith, Ashkaar, Isenmar, and Ossaria**—held together by seventeen ancient Plates and a fragile Accord. What starts as a quiet spring ferry crossing to Ferrow's Landing quickly pulls you into a circuit where every city hides its own fractures, every terrain transforms the battlefield, and your decisions carry lasting weight.

### Highlights
- **Play Chapter 1 Free in Your Browser:** Try the opening chapter right away at https://prismfall-game.cloud.run, then click **Export Save (`Game.rxdata`)** to carry your team straight into the full offline desktop build with zero lost progress.
- **Gen 1–9 Starter Choice:** Pick your partner from any of the 9 generations at Professor Larch's headland station.
- **Hand-Crafted Gen 5 Aesthetic:** Animated B2W2 battle sprites, custom Field Effects, vertical multi-tier Grand Maps, custom panoramas, and animated story moments.
- **28 Original Velmoran Regional Forms:** Discover region-native forms adapted to Velmora's cliffs, harbors, canopies, dunes, and fjords.
- **Built for Long Playthroughs:** Dynamic level caps, role-crafted Hard Mode, PrismNav (DexNav radar + EV/IV tracker), 2-page Accord Dossier Trainer Card, Poké Mart Shopper Card, free move relearning, and instant 1x–4x speed-up.

### Links & Community
- **Official Portal & Downloads:** https://prismfall.cloud.run
- **Chapter 1 Browser Demo:** https://prismfall-game.cloud.run
- **Community Discussions & Feedback:** https://github.com/reuben12358/prismfall/discussions
- **Official Discord:** *(add your permanent `discord.gg/...` invite here)*
```
