# Pokémon Prismfall — Release Candidate Dev Kit

> **Research and where to look (art, spriting, music, maps, fields):** [`research/README.md`](research/README.md). **Suggestions go in** [`gemini_recommends/`](gemini_recommends/); Claude reviews each one in `gemini_recommends/REVIEW.md`.
>
> **Live 24/7 Visual & Audio Review Hub:** https://reuben12358.github.io/prismfall/

A Reborn/Rejuvenation-style fangame for **Pokémon Essentials v21.1 + Elite Battle: DX**: 18 gyms across seven
kingdoms, 31 field effects, 156 hand-crafted sidequests, 25 6-Pillar Game Overs, choice-driven Festival of Champions,
multiple endings (incl. Golden Dawn & Kestrel `K5` secret superboss), and a full Ruin Route.

This kit is an **overlay**: copy its folders into an Essentials + EBDX project. It never overwrites stock files.

## Quick start (Windows)
1. **Base project + RPG Maker XP** — follow `Docs/SETUP.md` §1–3 (recommended base: the EBDX Renovation fork, pinned
   commit; fallback: Manurocker95's Essentials 21 + EBDX project).
2. **Close RPG Maker XP**, then copy this kit's `Plugins/`, `PBS/`, `Data/`, `Graphics/` and `Audio/` folders into your project
   root (merge folders; no stock file is replaced — PBS files are `*_prismfall.txt` additions, graphics are new names).
3. Run the game in **Debug** mode (it recompiles PBS + plugins). The first boot also says our map files were imported:
   click through. If the boot used to stop with "superclass mismatch for class PokemonSprite", that is a base-project
   bug: the kit's `Plugins/~Prismfall Base Fixes` works around it (details and the manual fix: `Docs/SETUP.md` §6).
4. Start a **New Game**. The first time, it asks to install the Prismfall tilesets and maps: say **Yes**. It backs up
   `Data/Tilesets.rxdata`, `MapInfos.rxdata` and `System.rxdata`, adds our tilesets, map tree and switch/variable names
   (needed: Essentials ignores event pages on unnamed switches above 100), and carries on into the prologue.
   The same installer is **Debug → Files options → Install Prismfall maps** (safe to re-run: it changes nothing twice).
5. New games start on the Dovetail's deck (`Plugins/Prismfall Maps/004_NewGameStart.rb`), so RMXP's
   "Set Starting Position" isn't needed. RPG Maker XP shows the maps and tilesets the next time you open the project.
6. Try things fast with **Debug → Prismfall tools…** (field battles, any Warden on their field, badges, party level)
   and **Debug → Prismfall Core…** (difficulty, starter, caps, Festival, narrative state, game overs, endings).
   Warp to the **Test Arena** (map 990) to battle on all 31 fields.

## What's in the kit
| Folder | Contents |
|---|---|
| `Plugins/Prismfall Core` | 18 badges + Trainer Card, level caps (`20..90 → 95 → 100`), 6 protagonists (`PLAYER_A–F`), difficulty modes, rival starter swap (Gen 1–9), Festival tournament + choice-driven draw, bonds/standing/resonance/choices, 25 6-Pillar game overs + cross-save Ledger, endings, dynamic titles, parallax panoramas, Ruin Route |
| `Plugins/Prismfall Field Effects` | Field engine (data-driven DSL, AI-aware), 31 fields, 4 seeds, Field Notes encyclopedia |
| `Plugins/Prismfall EBDX Bridge` | 54 bespoke field backdrops + transitions + ambient FX in EBDX (vanilla fallback) |
| `Plugins/Prismfall Bosses` | Rejuvenation-style multi-bar boss battles (incl. Kestrel `K5` dual-timeline gauntlet & postgame legendaries) |
| `Plugins/Prismfall Trials` | All 156 hand-crafted sidequests (`0` stubs), 8 regional Trial Boards, Event Pokémon, Ruin Contracts |
| `Plugins/Prismfall Cutscenes` | Expressive portraits (`FaceWindowVX`), speech bubbles, Rejuv-style cinematics, 96 Story CGs/pictures |
| `Plugins/Prismfall Mega` & `Z-Power` | Mega Evolution & Z-Move systems + Overdrive mechanics |
| `Plugins/Prismfall Debug Tools` | Debug menu shortcuts for testing |
| `Plugins/Prismfall Maps` | Map + tileset installer, New Game start, per-map default fields, tones, fogs, audio, story helpers |
| `Plugins/~Prismfall Base Fixes` | Loads first: works around the EBDX base projects' `PokemonSprite` boot error (SETUP §6), and draws characters the stock fonts lack (— – ₽ arrows) as look-alikes |
| `PBS/*_prismfall.txt` | 2,199 trainers (7,705 Pokémon across Standard/Hard/Casual), 93 trainer types, items, 131 wild encounter tables, 495 map metadata/connections |
| `Data/Map*.rxdata` | All 495 built maps (`0` unbuilt), plus `mapinfos_prismfall.txt`, `Tilesets_prismfall.rxdata` and `system_prismfall.txt` for the installer |
| `Graphics/` & `Audio/` | Full Gen 5 pixel-locked character/trainer/overworld suite, Desolation portraits, 54 EBDX battlebacks, Velmora UI overhaul, Gen 5 tilesets, and 136 installed BGM/ME/SE tracks |
| `Design/`, `Story/`, `Docs/` | Story bible (`00..16`), chapter scripts (`20..42`), choices/endings, world & gym puzzles, field compendium, credits (`Docs/CREDITS.md`), setup |
| `Tools/` | Static validators (`validate_trainers.py`, `validate_map_trainers.py`, `check_map_events.py`, `check_art_wiring.py`), map generator, packager (`package.sh`) |

## Status
**Release Candidate — Feature-Complete & Live Engine Verified (`mkxp-z`, Linux):**
- **495/495 maps built** (`0` unbuilt, `0` `[TODO]` tags across all 457 specs, `0` missing map trainers).
- **156/156 sidequests hand-crafted & live** (`0` stubs) + **25/25 6-Pillar Game Overs** + **Ruin Route Sprints 1–3**.
- **256/256 Ruby plugin files `ISeq` pass**, `0` boot warnings / `0` exceptions in live `mkxp-z`, `0` art wiring errors/gaps, `0` trainer legality errors, and `136/136` audio tracks packaged.
- **Remaining before public launch:** human full-game playthrough QA (Windows + Linux), final creator visual/audio sign-off on Channel 2 (`PLAYER_B` v13) & Channel 5 (optional BGM swaps), and bundling the final standalone ready-to-play release zip.
