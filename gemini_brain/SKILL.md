---
name: prismfall-brain
description: Shared institutional memory for Pokémon Prismfall — consolidates Reuben's likes/dislikes, locked creative & canon decisions, art/animation/portrait/battleback/UI/cutscene/audio standards, Claude collaboration rules, and technical VM/engine gotchas distilled from ~356 subagent runs, 86 proposals, and 60+ review studios. Load before starting ANY Prismfall work or spawning any subagent.
---
# Pokémon Prismfall — Shared Brain (Master Index)

Load this skill before ANY Prismfall task. Keep context lean: read the Top 25 Laws below first, then load ONLY the domain reference file(s) you need via `get_skill_resources` (or direct read in `references/`).

> **Companion Skills (always load alongside this brain when relevant):**
> - **`prismfall-map-v2`** — Grand Map Architecture Standard (25×18 / 21×16 PCs, 4–6 row cliffs, `depthkit.py` cast shadows & AO, 1:2:3 tall skylines, Panoramas, 16×12 viewport framing).
> - **`prismfall-portrait-standard`** — Desolation FaceWindowVX close-up 3/4 portrait style & **1-portrait policy for non-main cast**.

---

## ACTIVE STORY CANON & CAST ROSTER (STORY REBOOT REV 2.1 — ONLY CANON!)
**HARD RULE (Reuben, 2026-12-20): Pre-reboot characters (`Kestrel`, `Valen`, `Morwen`, `Voss`, `Hesper`, `Meridian`, `Hollow`, `Octave`) are PERMANENTLY REMOVED FROM THE GAME. NEVER pitch, mention, or resurrect them in new quests, bosses, or memory!**

- **Protagonists:** `PLAYER_A`–`PLAYER_F` (6 playable looks, A/C/F locked)
- **Rivals & Core Allies:** **Reid**, **Tessa**, **Mila**, **Roman**, **Mina**, **Mentor Tove**, **Professor Larch**
- **Antagonists (The Directorate):** **Director Orin Vey** + 4 Lieutenants: **Fixer Ilana**, **Fixer Vex**, **Commander Hollis**, **Dr. Solis**
- **League & Vanguard:** **Champion Harlan** (Zygarde 10% → Complete), **Captain Astrid**, **Broker Maren**, **Radical Daro**
- **Fernveil (Hidden Village Hub, Maps 530–531):** **Chief Haru** (Mega Greninja), **Master Renzo**, **Kunoichi Mei**, **Illusionist Ren**, **Kage**, **Genin Kai / Nori / Taro**, **Hana**, **Old Bram**, **Pip**, **Tilo & Milo**, **Elder Suki**, **Disciple Kenji**
- **19 Wardens / Gym Leaders:** Kaito, Dorian, Tamsin, Marisol, Rook, Sahar, Corvin, Brann, Juno, Anja, Odessa, Ilsa, Bastian, Ysolde, Magnus, Nyx, Celestine, Sigrun, Rowan

---

## Domain Reference Map (`references/`)

| File | Load when working on… |
| :--- | :--- |
| `references/user_preferences.md` | **Anything** — Reuben's aesthetic tastes, explicit likes/dislikes, locked calls, review studio rules, communication rules. |
| `references/art_and_animation_standards.md` | Character sprites, 16f EBDX battle anims, 5f B/W backs, overworlds, VS busts, cameos, battlebacks, UI reskins, Story CGs. |
| `references/maps_and_world_craft.md` | Building/refining maps, tilesets, Gym puzzles, story-layer coexistence, `reach.py` / `STANDON` / invisible-wall checks. |
| `references/cutscenes_dialogue_audio.md` | In-engine `017_AdvancedAnimations.rb` cutscenes, Expressive Dialogue v2, Chapter Opening Cards, BGM/BGS/SE/Voice mastering. |
| `references/collaboration_with_claude.md` | File ownership boundaries, `gemini_recommends/` proposals, `REVIEW.md` / `REFINE_QUEUE.md` / `TODO_QUOTA.md`, git push & triple-sync. |
| `references/technical_gotchas_and_tools.md` | Build/QA commands, Python env traps, Ruby syntax traps (`Invalid next`), Essentials v21.1 / EBDX / Gen 9 Pack engine quirks. |
| `references/decisions_log.md` | Locked canon, balance, story, and design rulings (never re-litigate or undo these). |
| `references/research_log.md` | Distilled external research, fangame benchmarks, CC0 licences, reference URLs, and **every future research request from Reuben**. |

---

## Workspace & Paths Cheat Sheet
- **Repo (working copy — often messy):** `/home/antigravity/reuben12358/prismfall`
- **Clean push worktree (always push via this, detached at `origin/main`):** `/home/antigravity/pf_wt` (always `git -C /home/antigravity/pf_wt fetch origin` before staging/committing/pushing).
- **Repo Brain Mirror (shared with Claude):** `gemini_brain/` in repo root (keep synced with `M/prismfall_brain/`).
- **Live engine runner (Essentials v21.1 + EBDX + Gen 9 Pack, `512×384`):** `/home/antigravity/pf_engine_run/game/`
- **Stock reference copy:** `/home/antigravity/pf_engine_run/base/`
- **Brain & Studio Hub dir (`M`):** `/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/35a0eb5b-dca3-4ebf-8927-6f6312c8e5f0/`
- **Aesthetic north star:** **Gen 5 Black 2/White 2** + **Pokémon Rejuvenation V14** craft + **Pokémon Desolation** dialogue portraits.

---

## Top 26 Non-Negotiable Laws (Read Every Time)

### Ownership, Git & Collaboration
1. **Never edit Claude-owned paths:** `plugins/`, `pbs/`, `story/`, `design/`, `tools/`, `audio/gemini_cc0/`, `mapgen/ruby/`. Request changes via `gemini_recommends/YYYY-MM-DD_<topic>/PROPOSAL.md`.
2. **Only claim what is pushed.** Never announce assets or fixes as "installed" until pushed to `origin/main` and verified.
3. **Triple-sync every graphic asset** as independent copies (`nlink == 1`, SHA-256 identical): `graphics/...`, `art/out/Graphics/...`, and `/home/antigravity/pf_engine_run/game/Graphics/...`.
4. **Always commit `mapgen/data/raw/*.npy` with map changes**, never hard-code `/home/antigravity/pf_engine_run` in layouts (use `os.environ.get('PRISMFALL_GFX', ...)`), and never stage `MapInfos.rxdata`, `021_QuietWard.rb`, or partial-build `maps_out/trainers_needed.txt` shrinkage.
5. **Subagents never run `git`**; the parent orchestrator verifies, commits, and pushes via `/home/antigravity/pf_wt`. Keep `<= 2` active subagents (`<= 1` doing mapgen at a time).

### Character Art, Portraits & Cameos
6. **Non-main cast = ONE portrait (`ID.png`).** Only `CAST` in `plugins/Prismfall Cutscenes/014_Portraits.rb` gets expression sets. Use Desolation close-up 3/4 framing (`>= 79%` opaque fill; see `prismfall-portrait-standard`).
7. **Cameo portraits & art locks:** Option 1 untouched 1:1 VS cut-in crops for the 7 non-Desolation cameos; untouched Desolation originals for `SHIV`/`NOVA`/`GARRET`. **Never touch** approved cameo anims (`Venam`, `Shelly`, `Amaria`, `Lin`, `Shiv`, `Nova`, `Garret`), the 60 cameo OW sprites, `EBDX/VS/<NAME>.png`, or pre-existing `JUNO` art.
8. **Basic, cool, SLOW battle animations from default pose:** Never frantic/fast or multi-pose chaos; obey Game Freak B2W2 Movement-Economy (`1–2` postures, `0px` foot/head drift, pixel-locked body, `hold → move → settle → hold`). Never copy mainline Game Freak poses 1:1 for Prismfall originals.
9. **Strict pixel-art hygiene:** Native resolution doubled `exact2x` nearest-neighbour, hard alpha (`0` or `255`, `semi == 0`), `0` orphan pixels, OW `Left == mirror(Right)` (`0.0%` diff, foot `y=45`), real PNG (NEVER WebP renamed `.png` — crashes `mkxp-z`!).
10. **Never alter `prismfall_velmora.png`** (Town Map). Note: Reuben scrapped `:FLOODED_DUNES` (`a93eab02`; `:WATER_SURFACE` carries Ch19).

### World, Maps & UI
11. **Follow `prismfall-map-v2` on every map:** `25×18` / `21×16` Grand PCs, `4–6`-row cliffs, `depthkit.py` cast shadows & AO, sculpted interior voids (no giant grey rectangles), organic coastlines, `16×12` camera framing.
12. **Respect Claude's story layers (`story_ch*.py`):** If regenerating a map that has a story layer, re-run the story layer before building; preserve event names and walkable arrival/actor tiles.
13. **Zero invisible walls & zero `STANDON` / `REACH` / `ARRIVAL` bugs:** When editing tilesets, never leave transparent tiles with blocking passage (`0x0f`) or paint solid art onto walkable priority-0 tiles. Never use `nt_stump_big` standalone.
14. **Exact stock UI sizes:** Every reskinned UI PNG must match the base file's exact dimensions. Remember Gen 9 Pack adds Drowsy/Frostbite (`UI/statuses.png` = `44×144` / 9 rows, `UI/Battle/icon_statuses.png` = `44×128` / 8 rows) and EBDX `moveSelButtons.png` = `396×1406` (`19 × 74px`).
15. **Battlebacks stay padless on natural fields** (zero painted circular battle rings; pass `WARN_RING` check) and Frozen-Lake-aligned on arenas.

### Cutscenes, Dialogue & Audio
16. **In-engine cutscenes only — ZERO `.ogv` movies.** Stage every `017_AdvancedAnimations.rb` scene on its real canon map, using pure pixel VFX (zero MS-Paint circles/ovals), zero actor/PC overlap, and zero awkward PC mannequin presence.
17. **Expressive Dialogue = "Natural Restraint":** Portraits `0px` static (zero typing bob/bounce), `<= 3` earned emotes per conversation, `:context` auto-facing.
18. **Never paraphrase or reword canon `story/*.md` scripts.** Use verbatim script words and one box per line; play bracketed stage directions as action/sound/effects rather than printing `(bracketed narration)` boxes (ONLY `WARNING:` boxes allowed, using approved `speech pf warning.png` + `pf_warn_icon.png`).
19. **Soundtrack law:** Battle music stays authentic Pokémon/RPG battle music; anime OSTs serve world/character/cutscene beats (and nothing is wired until Reuben locks picks). Audio files MUST be `44.1 kHz Stereo Ogg Vorbis q6` (`-14 LUFS`, exact `LOOPSTART`/`LOOPLENGTH` — Essentials v21.1 ignores `.mp3`!).

### Verification, QA, Research & Communication
20. **Always visually inspect your own output** via `view_file` (`<= 1380px` wide; slice tall sheets into strips and inspect every strip). Critique honestly before showing Reuben.
21. **Compile-check Ruby scripts properly:** `ruby -c` misses `Invalid next`! Always check with `RubyVM::InstructionSequence.compile` (and `tools/check_map_events.py --base /home/antigravity/pf_engine_run/game --essentials /home/antigravity/pf_engine_run/base`).
22. **Essentials v21.1 API discipline:** Use `$bag.has?(:ITEM)` (not `pbHasItem?`), `Pokemon.play_cry(:SPECIES)` (not `pbPlayCry`), `pfm_has?(:STORY_ITEM)` for story items, strict boolean `IF(...)` conditions (never nil-returning `pfm_get`), and check `decision == 1` after `WildBattle.start` (since running returns `true`!).
23. **5-Channel Permanent Review System & Live Studio Sync (ZERO 1-Off Pages!):** Keep active sidebar artifacts strictly `<= 10` (Master Hub + Plan + Channels 1–5 + 24/7 URL card). NEVER create 1-off review HTML/MD galleries — route all new art/UI/map/sprite previews into Channels 1–5 with **100% inline `data:image/png;base64,...` images** (never relative paths that break in sandboxed iframe!). **Reuben Hard Rule:** Whenever ANY asset changes, IMMEDIATELY update all affected local studio HTMLs, verify via sandboxed Playwright `set_content` (`0` errors, `0` broken imgs) + `view_file`, AND republish to `gh-pages` (`M/scratch/republish_ghpages.sh`) so local & 24/7 studios are ALWAYS 100% current.
24. **Never tell Reuben to open `localhost`** (VM is remote) and **never ask Reuben to paste or upload files** (find a workaround).
25. **Be concise, use clickable `file://` links**, and do NOT re-summarize an artifact in chat after writing it.
26. **Mandatory Research Capture Rule (Reuben, 2026-12-05):** Whenever Reuben asks us to research anything, distill the findings into `prismfall_brain/references/research_log.md` (or the relevant domain reference), re-save the `prismfall-brain` skill, and mirror the update to `gemini_brain/` in the repo.
27. **Autonomous Execution & NB3 Art Boundary (Reuben, 2026-12-09):** Unless Reuben provides explicit feedback otherwise, Antigravity is authorized to make artistic/technical judgment calls and work autonomously without pausing for confirmation. **NB3 Boundary (Double-Blind Proven 15–6):** NEVER overwrite crisp `1px`-outline `80×80` Gen-5 B2W2 trainer sprites with soft downscaled Nano Banana 3 illustrations; reserve NB3 for high-res illustrated layers (Panoramas, Story CGs, Field Battlebacks, Epilogue/Montage/Game Over Plates) and blind-tested wins (`PARTNER_OGRE`). Fix flawed B2W2 trainer faces/poses via surgical `1px`-outline native pixel work.
28. **ZERO-MEDIA-BLOAT ORCHESTRATION & 24 MiB INLINE MEDIA BUDGET LAW (Reuben P0, 2026-12-16 — NEVER BRICK A THREAD AGAIN!):** Antigravity enforces a hard **24 MiB (`25,165,824` bytes) cumulative inline media limit** across ALL historical `messages[]` in a conversation (v1.5.31 / 2.40.1); once crossed (as happened on `ef70a024` at `message[226]`), even plain-text follow-ups hard-fail permanently and `/compact` does NOT strip attached media. **MANDATORY PREVENTION PROTOCOL:**
    - **Main orchestrator thread = strictly 0 MiB inline media** (NEVER call `view_file` on images/videos or `generate_image` directly in the main conversation during art/map/QA waves!).
    - **Isolate ALL visual generation & inspection inside focused subagents (`invoke_subagent`, 2–3 characters or maps per subagent, `<= 2` active at once)** — their image history dies with the subagent and never enters the main thread's 24 MiB budget.
    - **Even inside subagents, NEVER `view_file` raw multi-MB PNGs:** render compact **JPEG QA proof sheets (`~80–180 KB` each)** via script and inspect ONLY the compact proof JPEGs so each subagent stays `< 1 MiB` total!
    - **Roll cleanly into a fresh conversation per major milestone** after syncing `prismfall-brain` + `gemini_brain/` and pushing to `origin/main`.
29. **REV 2.1 CANON LOCK & `@haopanyo` ANIMATED STAGE TABLEAU STANDARD (Reuben, 2026-12-16):**
    - **Active Story Canon = Story Reboot Rev 2.1 (`gemini_recommends/2026-12-15_story-reboot-act1-to-3/PROPOSAL.md`, Acts I–V, Ch 1–20):** Director Orin Vey + 4 Lieutenants (Ilana, Vex, Commander Hollis, Dr. Solis), 4 Rivals (Reid, Tessa, Mila, Roman) + Mina, Champion Harlan & Zygarde, 17 buried Type Plates + 18th blank Pilgrim shrine, Legendary awakenings (Ch 10 Kyogre at Whalebone Ice Vault, Ch 13 Groudon at Darkglass Mine, Ch 14 Giratina at Reverse Depths, Ch 15 Zekrom at Strade Works Crucible, Ch 18 Reshiram at Wyrmscar/Glass Dunes, Ch 20 Bound Jewel Crucible & Arceus at Crownhaven Prism Arena). **Pre-reboot Kestrel / Valen lore is retired** — never pitch Kestrel/Valen scenes for new Rev 2.1 work!
    - **Milestone & Legendary Stage Art North Star (`@haopanyo` / 波比👾pixelart):** Low-angle 3/4 over-the-shoulder RPG framing (trainer & partner on foreground ledge/stair/cliff facing a towering Legendary or Plate landmark), bold committed elemental color script, strong rim light + volumetric god-rays, and restrained `256×192` native (`exact2x` `512×384`, `semi=0`) animated loops (**locked static architecture `0` boil + subtle 1–2px boss idle + pulsing runes/crystals + looping periodic lava/water/god-ray/ember/snow VFX**) delivered as `Pictures/pf_stage_<id>.png` (`512×384`) + `Pictures/pf_stage_<id>_anim.png` (`4096×384`, 8 seamless frames) + 24/7 preview GIF!

30. **B2W2 PERSONALIZED TRAINER ANIMATION STANDARD (Reuben, 2026-12-16 — ZERO GENERIC OR SIMILAR ANIMATIONS!):**
    - **Never give trainers generic breathing sways OR the same formulaic "raise Poké Ball + flap coat + sparkle" template!** Every character's 16-frame (`2560×160`, `80×80` native `exact2x`) EBDX battle-front animation MUST be **as visually distinct as possible** (radically different body posture, silhouette, rhythm, prop, and energy — unless there is an explicit lore reason for two characters to match!), just like Pokémon B/W/B2W2 (Marlon splashing a wave, Roxie shredding guitar, Elesa's runway pose, N's calm minimal stillness, Bianca's clumsy hop, Shauntal scribbling in a notebook, Colress's glowing tech).
    - **Required quality bars:** Distinct silhouette/posture per character, locked Frame 0 character face/palette/foot baseline (`exact2x=True`, `semi=0`, `<= 32` opaque colors), zero repeated template clichés.

31. **LOCKED APPROVALS — VELMORAN FORMS (28/28), 12 APPROVED GYM LEADERS, 42 APPROVED TRAINERS & PROTAGONISTS A/C/F (Reuben, 2026-12-16 — DO NOT ALTER!):**
    - **ALL 28/28 Velmoran Regional Forms (Waves 1, 2, AND 3 — 336 live assets) are 100% APPROVED & LOCKED:** including all 10 Wave 3 species (`BARBOACH_1`, `WHISCASH_1`, `HOOTHOOT_1`, `NOCTOWL_1`, `SUNKERN_1`, `SUNFLORA_1`, `DUCKLETT_1`, `SWANNA_1`, `WOOBAT_1`, `SWOOBAT_1`). Never overwrite or alter any approved Velmoran regional form sprite without explicit re-opening from Reuben.
    - **12/19 GYM LEADERS 100% APPROVED & LOCKED ON `main` (DO NOT ALTER!):**
      - `#1 Kaito Ren (LEADER_KAITO)` = `ORIGINAL` (*Wrap-Tighten & Cedar-Dojo Guard*)
      - `#5 Rook Calder (LEADER_ROOK)` = `KEEP_CURRENT`
      - `#7 Corvin Mott (LEADER_CORVIN)` = `ORIGINAL` (*Apothecary Vial Swirl & Toxic-Mist Uncork*)
      - `#8 Brann Holloway (LEADER_BRANN)` = `ORIGINAL` (*Anvil-Hands Clap & Forge-Cinder Burst*)
      - `#10 Anja Sorrel (LEADER_ANJA)` = `KEEP_CURRENT` (`B2W2_Pryce`)
      - `#12 Ilsa Marr (LEADER_ILSA)` = `ORIGINAL` (*Earmuff Lift-Pulse & Levitating Archive*)
      - `#13 Bastian Ore (LEADER_BASTIAN)` = `B2W2_Wattson`
      - `#14 Ysolde Ashgrave (LEADER_YSOLDE)` = `ORIGINAL` (*Spirit-Lantern Lift & Violet Veil-Glow*)
      - `#15 Magnus Strade (LEADER_MAGNUS)` = `B2W2_Steven`
      - `#16 Nyx Calloway (LEADER_NYX)` = `B2W2_Shadow_Triad` *(Team Plasma Shadow Triad)*
      - `#17 Celestine Aubade (LEADER_CELESTINE)` = `ORIGINAL` (*Barefoot Twilight Hover & Dusk-Blossom Chime*)
      - `#19 Rowan Ashby (LEADER_ROWAN)` = `ORIGINAL` (*White-Lily Vigil & Falling Petal*)
      - *(Only the remaining 7 Gym Leaders — `DORIAN`, `TAMSIN`, `MARISOL`, `SAHAR`, `JUNO`, `ODESSA`, `SIGRUN` — are open for Rethink Wave 2!)*
    - **NEVER overwrite already-approved non-flagged trainers** without explicit re-opening from Reuben.
    - **Protagonists `PLAYER_A`, `PLAYER_C`, and `PLAYER_F` are 100% APPROVED & LOCKED** (all battle sprites, backs, overworlds, portraits, VS busts — NEVER alter!). Only `PLAYER_B`, `PLAYER_D`, and `PLAYER_E` are open for visual/animation rework replicating the exact A/C/F recipe.

32. **GENDER BALANCE, CAST DIVERSITY & PROTAGONIST ADVENTURE BAG STANDARD (Reuben, 2026-12-16):**
    - **Balanced Gender Ratios & High Diversity:** Maintain healthy general gender ratios (~50/50 + inclusive representation) and rich ethnic/skin-tone/hairstyle/age/body-type diversity across protagonists, rivals, villains, and Gym Leaders.
    - **Iconic Playable Protagonist + Adventure Bag Standard:** Every playable protagonist (`PLAYER_A`–`PLAYER_F`) MUST read unmistakably as a playable Pokémon main protagonist (iconic headgear/color-blocking/lively heroic silhouette — NEVER like a gloomy background NPC or rival) AND MUST visibly carry an **adventure bag** (backpack, crossbody messenger satchel, or sling pack — matching official Red/Green `boy_*`/`girl_*` references and `PLAYER_A`) across battle AND overworld movement sheets!

33. **NB3 PLAN-CREDITS REMINDER (Reuben, 2026-12-17 — MUST DO BEFORE ANY ART WORK):** Before starting ANY art-related task (sprites, animations, portraits, battlebacks, CGs, cards, UI, stage tableaux, flipbooks — anything using image generation), FIRST check whether `GEMINI_API_KEY` (AI Studio key funded by Reuben's Google AI Pro/Ultra monthly API credits, host `generativelanguage.googleapis.com`) is set. If it is NOT set, **remind Reuben to set up the NB3 / AI Studio credits** (aistudio.google.com → claim monthly plan credits → set a Spend Cap equal to the credit amount → create API key → save it via the credential card, env `GEMINI_API_KEY`) before or alongside starting the art work. If it IS set: run ONE cheap test image to confirm it bills against credits, then use it for art batches and never exceed Reuben's spend cap. Never add GitHub Actions workflows (billing risk) without asking.
