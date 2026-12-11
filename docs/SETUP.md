# Prismfall — Setup Guide (Windows, from nothing to a running field battle)

You'll end up with: an Essentials v21.1 + EBDX project that loads our four plugins and PBS, plus a working
**Debug → Prismfall tools...** menu for testing a battle on any field in about two minutes.

**Short version:** install RPG Maker XP → clone the base project → copy our `Plugins/` + `PBS/` (and later
the maps) in → playtest while holding **Ctrl** → Debug → **Prismfall tools...** → **Field test: wild battle**.

---

## 1. Install RPG Maker XP (the map editor)

Essentials runs on its own engine (mkxp-z). You only need RPG Maker XP (RMXP) to **edit maps and events**.

| Option | Notes |
|---|---|
| **Steam** — [RPG Maker XP, app 235900](https://store.steampowered.com/app/235900/) | $24.99, often discounted. It was free for a few days in Feb 2024 ([GamePressure](https://www.gamepressure.com/newsroom/create-your-own-rpg-for-free-rpg-maker-xp-available-on-steam/z4692c)), so check your library. The store page still says "64-bit OS is NOT supported". That text is stale: RMXP is in everyday use on 64-bit Windows 10/11 (based on community use, not tested here). |
| **Official trial** — [rpgmakerweb.com free trials](https://old.rpgmakerweb.com/download/free-trials/trial-rpg-maker-xp) | Windows only. Needs your name and email. The trial length isn't stated. |
| **macOS** | Run RMXP under a Windows-compatibility layer: [CrossOver](https://www.codeweavers.com/compatibility/crossover/media/rpg-maker-xp), PortingKit or Whisky. A community user [develops this way with PortingKit](https://www.pokecommunity.com/threads/pokemon-essentials-on-linux.529066). mkxp-z has native macOS builds for running the game. |
| **Linux / Steam Deck** | Run RMXP through Steam with Proton (try Proton GE if it misbehaves), or use Bottles/Wine. One user reported that RMXP's **Playtest** button doesn't launch under Proton ([thread](https://www.pokecommunity.com/threads/pokemon-essentials-on-linux.529066)). Run `Game.exe debug` through Wine or Bottles instead (see §4). |

You don't need the RTP: Essentials ships every graphic it uses.

## 2. Get the base project

Both options are full v21.1 projects with everything pre-installed. Our plugins load on either, but **option A is
the one the game is played and tested on** (see "Which base the tests run on" below). Use it unless it breaks for you.

### Option A (recommended): ChromeValiant's *Open-Source EBDX Renovation Project*

This is a fork of option B's repo ([Eevee Expo resource 1831](https://eeveeexpo.com/resources/1831/), whose download redirects here).
It ships with the v21 frame-rate fix already applied, rebuilt animation timing, animated Gen 1–9 sprites,
Gen 9 Pack 3.3.8, mouse support, SOS/HP-threshold scripting and built-in terrain visuals.

```
git clone https://github.com/ChromeValiant/Pokemon-Essentials-21-With-Unofficial-EBDX Prismfall
cd Prismfall
git checkout 452d27ca     # the commit we checked (2026-10-25); remove this line to take newer commits
```

| Component | Version (from each `meta.txt`) |
|---|---|
| Essentials + v21.1 Hotfixes | 21.1 / 1.0.9 |
| **Elite Battle: DX** (plugin Name unchanged) | **4.0** |
| Luka's Scripting Utilities | 3.3.2 |
| Generation 9 Pack | 3.3.8 |
| Also included | EBDX Stat Boost Overlay 1.3, Easy Mouse System 2.0, Pokémon World Tournament |

Caveats:
- It's young: v4.0 came out Oct 2026 and it has no tagged releases.
- GitHub issues are disabled; bug reports go to the [Eevee Expo thread](https://eeveeexpo.com/threads/9239/).
- The author is on hiatus until after Thanksgiving 2026.
- Open reports there:
  - Mouse quirks
  - Hidden Power
  - PC box sprite centering
  - Camera drift after trainer wins
  - A debug "advanced wild battle" error
  - A Route 1 sample-NPC IV error inherited from the base port
- If something breaks for you, use option B.

### Option B (fallback): Manurocker95's *Pokemon-Essentials-21-With-Unofficial-EBDX*

Eevee Expo's download button for the EBDX port ([resource 1338](https://eeveeexpo.com/resources/1338/)) redirects to this repo.
It's the original port that option A forks; last updated Sep 2024.

```
git clone https://github.com/Manurocker95/Pokemon-Essentials-21-With-Unofficial-EBDX Prismfall
```
(Or use GitHub's **Code → Download ZIP** / the latest release's Source.zip, then unzip it to a short path such as `C:\Games\Prismfall`.)

What's inside option B, read from each plugin's `meta.txt` in the repo:

| Component | Version | Plugin Name (for Requires lines) |
|---|---|---|
| Pokémon Essentials | 21.1 | — |
| v21.1 Hotfixes (Maruno) | 1.0.9 | `v21.1 Hotfixes` |
| Elite Battle: DX, unofficial port (Manurocker95) | 1.4.7.1 (E21) | **`Elite Battle: DX`** |
| Luka's Scripting Utilities | 3.3.2 | `Luka's Scripting Utilities` |
| Generation 9 Pack (Caruban) | 3.2.5 | `Generation 9 Pack` (it requires Hotfixes 1.0.9) |
| Pokémon World Tournament | — | — |

It also includes `PBS/EBDX/*.txt` (EBDX metrics, trainer and Pokémon data), `Graphics/EBDX/` (Gen 1–5 animated
battlers, backdrops and UI), the Gen 1–9 PBS and 71 sample maps.
The top commit is *"framerate setup and last item hotfix"*.

> **Alternative: build it by hand.**
> 1. Download [Essentials v21.1](https://eeveeexpo.com/essentials/download) (MediaFire).
> 2. Add the [v21.1 Hotfixes plugin](https://eeveeexpo.com/resources/1376/) into `Plugins/v21.1 Hotfixes/` ([direct link](https://www.mediafire.com/file/znhw2jk5judt3ga/v21.1_Hotfixes.zip/file)).
> 3. Add the original EBDX resources and LUTS from the port's mirror ([Google Drive](https://drive.google.com/drive/folders/16DH91kXF2_A3fd8ujiS71LfjEKJ67dJu)): unzip `EBDX_vanilla.zip` and `LUTS_v19.zip` into the project, keeping their folder structure.
> 4. Replace `Plugins/Elite Battle DX` and `Plugins/Luka's Scripting Utilities` (and its meta.txt) with the copies from the repo above.
>
> This is exactly what the repo already contains, so only do it if you need a clean v21.1 install.

### Which base the tests run on, and what differs between the two

Everything that checks the game runs on **option A**: the headless suites (`tools/harness/run_*.rb`, in a folder
built by `python3 -I tools/harness/make_run_copy.py --base <option A project> --dest <folder>`), the validators
(`tools/validate_*.py` and `tools/validate_fields.rb`, whose reference is option A's `PBS/`), and the real-engine
captures. Every suite prints the base it ran on and `docs/CHECKS_REPORT.md` names it. Until 2026-12-10 the suites
and validators ran on option B's data while the game was played on option A.

The two bases ship different Generation 9 Pack versions and their data is not the same:

| | Option A (3.3.8) | Option B (3.2.5) | With Prismfall installed |
|---|---|---|---|
| Move data | 134 moves differ: 17 older slicing moves have the `Slicing` flag, wind and punching flags are set, Gen 9 recovery moves have 5 PP, 11 powers and 2 accuracies changed | older values | **Same on both.** `~Prismfall Base Fixes/007_BaseDataSync.rb` writes option A's value into the loaded data |
| Stats and abilities | Gallade has Sharpness, Shiftry Wind Rider; Mega Scizor and Mega Metagross have their real stats; Zacian, Zamazenta, Cresselia as in Gen 9 (16 species and forms) | Gallade has no Sharpness; Mega Scizor's Speed, Sp. Atk and Sp. Def are in the wrong order | **Same on both** (the same file) |
| Learnsets | Gen 9 (Scald, Toxic and others removed from many species) | through Gen 8 | **Differ.** Our trainers are legal on option A. On option B a TM can teach more |
| Megas | the 47 of Gen 6/7 plus the Legends Z-A Megas (45 more stones) | the 47 | Prismfall hands out the 47; the others are in nobody's hands |
| Shadow Pokémon data, item prices | present, higher prices | absent, older prices | Differ; Prismfall uses neither |

`007_BaseDataSync.rb` is generated: `python3 -I tools/gen_base_sync.py` rewrites it from the two bases' PBS,
`--check` says whether it is current, and `tools/harness/run_base_sync.rb` checks the loaded data on either base
(option A: the table changes nothing; option B: 147 move fields and 16 species fields).

One learnset rule is Prismfall's own, on both bases: **TM49 Scald** is a pickup in Ebb Hollow (Chapter 5) and three fields are built
around the move, but option A's Gen 9 learnsets took it from most of the species that learned it through Gen 8.
Those 91 species and forms (Pelipper, Toxapex, Politoed, Gastrodon, Golduck, the Water starters and so on) get it back
as a TM move (`LEGACY_TUTOR_MOVES` in the same file; `tools/validate_trainers.py` reads it).

## 3. Drop in Prismfall

Close RPG Maker XP first: it overwrites `Data/*.rxdata` when it saves. Back up the project folder.

1. **Plugins.** Copy every folder of the kit's `Plugins/` into `<project>/Plugins/` (Core, Field Effects, EBDX Bridge,
   Bosses, Cutscenes, Debug Tools, Maps and `~Prismfall Base Fixes`).
   Each folder must contain its `meta.txt` directly (`Plugins/Prismfall EBDX Bridge/meta.txt`), not a nested folder.
   Load order follows the dependencies automatically: EBDX → Field Effects → Bridge. `~Prismfall Base Fixes` loads
   before every other plugin on purpose (see §6, "superclass mismatch"); keep the `~` in its folder name.
2. **PBS.** Copy our PBS files into `<project>/PBS/`. They ship with suffixes, so no stock file is edited:
   `trainer_types_prismfall.txt`, `trainers_prismfall.txt`, `items_prismfall.txt` (field seeds),
   `encounters_prismfall.txt` and `map_metadata_prismfall.txt`.
   Essentials v21.1 merges every `PBS/<base>_<suffix>.txt` with `PBS/<base>.txt` when it compiles
   (`Compiler.get_all_pbs_files_to_compile`). Our encounters use map IDs 100+, so the sample maps' encounters stay intact.
3. **Battle graphics (optional at first).** Put field backdrops in `Graphics/EBDX/Battlebacks/battlebg/` (see
   [ART_ASSETS.md](ART_ASSETS.md)). Until you do, every field uses a tinted stock EBDX room with its particle FX,
   so fields are playable on day one.
4. **Maps and tilesets.**
   1. Close RMXP and back up `Data/`.
   2. Copy the kit's `Data/` (the `MapNNN.rxdata` files, IDs 100+, plus `mapinfos_prismfall.txt`,
      `Tilesets_prismfall.rxdata` and `system_prismfall.txt`) and `Graphics/` (`Tilesets/`, `Autotiles/`, `Fogs/`: new file names only;
      `Autotiles/Dirt.png` is byte-identical to the stock file) into the project.
   3. Launch in Debug mode (§4) and start a **New Game**. The first time, it asks to install the Prismfall tilesets and
      maps: say Yes and the game carries on into the prologue. The same installer is **Debug → Files options → Install
      Prismfall maps**; running it again changes nothing. It:
      - backs up `Data/Tilesets.rxdata`, `Data/MapInfos.rxdata` and `Data/System.rxdata` once (`*.prismfall-bak`);
      - writes our tilesets (IDs 30, 33, 34, 40) into `Tilesets.rxdata`, padding the empty slots below them, and never
        overwrites a differently named tileset at the same ID (it reports it instead);
      - adds our maps to `MapInfos.rxdata` with their names and tree, including renaming the `MAP100`-style entries that
        Essentials' compiler makes for new map files on every Debug boot. Other existing entries are never changed.
      - names our Game Switches and Variables (S101+, V101+, from `Data/system_prismfall.txt`) in `System.rxdata`,
        raising RMXP's maximum. This is required, not cosmetic: Essentials v21.1 ignores an event page's switch condition
        when `System.rxdata` has no entry for that switch, and the base projects define only 100. Names you already gave
        an ID are kept and reported.
   4. Reopen RMXP: the new maps appear in the map tree with their tilesets.
   - Tilesets 33 and 40 are tall sheets (about 90,000 px). Essentials wraps them into columns; that needs a GPU whose
     maximum texture size is at least 8192 (any current GPU; very old integrated graphics stop with "Tileset is too long").

## 4. Compile and launch in Debug mode

Debug mode is what compiles plugins and PBS and unlocks the Debug menu.

- **From RMXP:** open `Game.rxproj` and press **Playtest** (F12). This runs in debug mode.
- **Without RMXP (Linux/macOS/Proton):** run `Game.exe debug`.

**First launch:** hold **Ctrl** while the window opens (until the console shows *Compiling...*). Ctrl forces a full
recompile of the PBS, the plugins (`Data/PluginScripts.rxdata`) and EBDX's own data (`PBS/EBDX/*.txt` →
`Data/*.ebdx`, compiled by `CompilerEBDX.compile`, debug mode only).

**Later:** Essentials recompiles changed PBS and plugins automatically. To force a recompile, hold Ctrl on launch or use
**Debug menu (F9) → Files options... → Compile data**.

Check the console:
- It should list `Prismfall Core`, `Prismfall Field Effects`, `Prismfall EBDX Bridge` and `Prismfall Debug Tools` as loaded.
- Our bridge lists EBDX as `Optional`, so the project also runs **without EBDX**: the bridge then swaps vanilla
  `Graphics/Battlebacks/<backdrop>_bg/_base0/_base1/_message` instead.

## 5. Test a field battle quickly

Start or load a save, press **F9** (Debug) → **Prismfall tools...**:

| Entry | What it does |
|---|---|
| **Field test: wild battle** | Pick a field (or *[No field]*), a species and a level. Runs with `canLose`. |
| **Field test: trainer battle** | Pick a field, then any trainer from trainers.txt. |
| **Warden battle (1-18)** | Fight a Warden on their signature field. It offers to set your party to that gym's level cap and heal first. The difficulty variant follows the current mode. Needs our trainers PBS compiled. |
| **Set badge count (0-18)** / **Set whole party level** / **Heal party** | Setup helpers. |

**Live field changes in battle:** in any battle press **F9** → **Field effects...** → **Field effect** (added by Field
Effects) → change the field, change its stage, or rotate the borrowed effects. Each change fires
`:prismfall_field_changed`, and the bridge fades the backdrop to the new field. This is the quickest way to check
art, FX and transitions (e.g. VOLCANIC → ASHEN_WASTE, or FLOWER_GARDEN stages 1→5).

**From an event** (a test NPC):
```ruby
setBattleRule("field", :VOLCANIC)     # field for the next battle only
WildBattle.start(:CHARMANDER, 20)     # or TrainerBattle.start(:LEADER_BRANN, "Brann")
```
For a per-map default, add `FieldEffects::MAP_FIELDS[map_id] = :FIELD_ID` in any plugin that loads after Field Effects.
**Ctrl** held while a battle starts in debug mode *skips* the battle (vanilla behaviour), so don't hold it then.

---

## 6. Known EBDX-on-v21 issues and fixes

**Option A (Renovation) already fixes the first and third rows:** its `mkxp.json` ships with `"syncToRefreshrate": false, "fixedFramerate": 60`, and it has no trainer out-of-place hotfix or delta-time switches (the `Config.rb` constants named below exist only in option B). The other rows apply to both options.

Sources: the port's [discussion thread](https://eeveeexpo.com/threads/6958/), its
[update log](https://eeveeexpo.com/resources/1338/updates), its [reviews](https://eeveeexpo.com/resources/1338/reviews)
and the port's code (`Plugins/Elite Battle DX/[003] Config/Config.rb`).

| Symptom | Cause | Fix |
|---|---|---|
| **Boot stops: `superclass mismatch for class PokemonSprite`** at `[Elite Battle: DX] UI Fixes.rb:4` (both base projects, with or without Prismfall) | Base-project bug. Essentials v21.1 defines `class PokemonSprite < Sprite`; EBDX defines its own unrelated `class SpriteWrapper` (`Battle Core/EBDX SpriteWrapper.rb`) and then reopens the class as `class PokemonSprite < SpriteWrapper`. Ruby refuses a reopened class with a different superclass. Reproduced on an untouched copy of the Renovation fork (commit 452d27ca) in mkxp-z 2.4.2. | Nothing to do with the kit installed: `Plugins/~Prismfall Base Fixes` loads first and drops the superclass from that one line in memory (no file is changed). Without the kit, or if you prefer to fix the file: in `Plugins/Elite Battle DX/[000] Scripts/Battle UI/UI Fixes.rb`, change line 4 from `class PokemonSprite < SpriteWrapper` to `class PokemonSprite`, then hold Ctrl on the next launch so the plugins recompile. The class body only adds `constrict`, which works on the stock class. |
| **Boxes instead of — – ₽ or arrows in text** | No font the base projects ship has the em dash, en dash or ₽, and the message font (Power Green) has no arrows. | Nothing to do with the kit installed: `Plugins/~Prismfall Base Fixes/002_Font_Glyphs.rb` draws them as `--`, `-`, `$`, `->`/`<-`/`^`/`v` at display time (Bitmap#draw_text / text_size); the text itself is unchanged. Smart quotes, … and é are real glyphs and stay. |
| **Battle animations too fast** on 120/144 Hz monitors, or intros and fades too slow | v21 timing is in seconds, but EBDX animates per frame. The repo's `mkxp.json` has `"syncToRefreshrate": true`, so the frame rate equals your monitor's refresh rate. | In `mkxp.json`, set `"syncToRefreshrate": false` and add `"fixedFramerate": 60` (option names from mkxp.json's own comments). Then try `USE_DELTA_TIME_HOTFIX` in Config.rb both ways (default `false` = frame-based with the SceoFlash13 hotfix; `true` = delta-time waits, added in the port's May 2024 updates). Option A is preconfigured this way. |
| **Crash at battle start:** `undefined method 'has_key?' for nil` in `Scene Backdrops.rb … adjustMetrics` (reported in the thread, no fix posted) | From the code: `adjustMetrics` reads `EliteBattle.get(:battlerMetrics)`, which is filled from `Data/metrics.ebdx`. If `PBS/EBDX/metrics.txt` is missing, never compiled, or lacks `[BATTLERPOS-0]` / `[BATTLERPOS-1]`, the hash is empty and the method crashes. | Make sure `PBS/EBDX/metrics.txt` exists (it's in the repo), then launch in **debug mode holding Ctrl** so `Data/metrics.ebdx` is rebuilt. Release builds must ship `Data/*.ebdx`, because EBDX only compiles in debug mode. |
| **Trainer sprite out of place / camera shows the void** after a trainer's end speech (option B) | Known port issue | `USE_TRAINER_OUT_OF_PLACE_HOTFIX` in Config.rb (default `true` in this repo). If trainers drift, set it to `false` (one user reported the camera fixed itself after one F12 reset). SceoFlash13's manual patch to `pbShowOpponent`/`pbHideOpponent` in `Battle Modifiers/Scripted Battles.rb` is in thread page 2. Option A removed this hotfix. |
| **Animated trainer sprites look small or slow** | Scale | `TRAINER_SPRITE_SCALE = 2` in Config.rb (confirmed by a user). |
| **White flashes and a 1–3 s delay** at wild encounters or faints (2025 reviews) | Unresolved in 1.4.7.1 | Try the frame-rate fix above. Option A reports fixing the pre-battle music delay and lag. |
| **`NameError: uninitialized constant EliteBattle::SKIP_CACHED_DATA`** | Your Config.rb is older than the scripts | Update the whole `Plugins/Elite Battle DX` folder (1.4.7.1 defines it). |
| **Crash when a Pokémon must use Struggle** (thread page 1) | Some EBDX code looks up Struggle's move data | If you hit it, add a `PBS/moves_ebdxfix.txt` with a `[STRUGGLE]` entry (`FunctionCode = Struggle`, Power 50, Type NORMAL, Physical, TotalPP 1, Target RandomNearFoe). Metronome already excludes the `Struggle` function code. Not reproduced here. |
| **Map `BattleEnv` in `PBS/EBDX/maps.txt` ignored** (thread page 2) | Unresolved | Doesn't affect fields: the bridge sets the room directly. For plain maps, call `EliteBattle.set(:nextBattleBack, {...})` before the battle. |
| **Plugins don't compile** | Folder layout | Every plugin needs its own folder with `meta.txt` directly inside it. Delete `Data/PluginScripts.rxdata` and relaunch while holding Ctrl. |
| **Static or blurry Gen 6+ sprites, oversized Gen 9 sprites** | The port bundles only Gen 1–5 animated sprites. Gen 6–9 use Gen 9 Pack statics with their own metrics. | Static sprites must match the animated frame size (the maintainer's advice). Use the Sprite Positioner port ([resource 1339](https://eeveeexpo.com/resources/1339/)) to fix metrics. See RESOURCES.md for animated packs. |
| **Following Pokémon EX** sendouts | — | Keep `USE_FOLLOWER_EXCEPTION = true` (EBDX Config.rb). |

**Incompatible with EBDX:**
- **Deluxe Battle Kit and its add-ons.** Lucidious89: *"I specifically made this plugin incompatible with EBDX"* ([thread](https://eeveeexpo.com/threads/7778/page-2)).
- **ZUD.** The EBDX port's page says it never will be compatible.

## 7. Bridge notes for developers

- The bridge hooks `Battle::Scene#loadBackdrop` and drives EBDX's own `BattleSceneRoom#reconfigure(data, transition)`,
  the same call EBDX's sample battle scripts use. EBDX never reads `battle.backdrop`, so vanilla battlebacks only matter without EBDX.
- If a script sets `EliteBattle.set(:nextBattleBack, ...)` for a battle, that backdrop is kept at battle start
  (`PrismfallEBDX::RESPECT_SCRIPTED_BACKDROP`). Later field changes still swap it.
- Tuning lives in `Plugins/Prismfall EBDX Bridge/001_Bridge_Config.rb`:
  - `AMBIENT_FX` / `FX_DENSITY` for low-end PCs
  - per-field transitions, tones and particle emitters
  - `TRANSITION_OVERRIDES` for specific A→B changes (e.g. steam grey for VOLCANIC→ASHEN_WASTE, distortion into BLEED)
- Bridge errors never stop a battle; a failing FX layer just switches itself off.
  - In debug mode they print as console warnings (`[Prismfall EBDX Bridge] ...`).
  - With `$INTERNAL` on, they also go to `Data/debuglog.txt` via `PBDebug.log`.
