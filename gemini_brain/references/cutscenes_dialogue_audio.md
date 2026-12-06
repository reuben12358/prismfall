# Cutscenes, Expressive Dialogue, Chapter Cards & Audio Standards

Consolidated from `ANIME_CUTSCENE_PACING_BIBLE.md`, Expressive Dialogue v2, Chapter Opening Cards, `017_AdvancedAnimations.rb`, `REVIEW.md`, and Audio Studios v4.3–v5.1.

---

## 1. In-Engine Cutscenes (`plugins/Prismfall Cutscenes/017_AdvancedAnimations.rb`)
- **Zero `.ogv` movies (Permanent Directive):** Every cutscene is live in-engine RPG Maker XP tilemap choreography inside `017_AdvancedAnimations.rb` (dispatched via `016_Movies.rb` `pfm_cutscene(:ID)`). Never build AI `.ogv` slideshows.
- **Stage on REAL canon maps only:** A scene stays a logged no-op (`:staged != :canon`) until choreographed on the actual canon map IDs (swapping the map ID alone is invalid because every tile coordinate changes).
- **Mandatory Visual Critic Gate (Zero Shipped Defects):**
  1. **Zero actor-through-actor / actor-through-PC collisions:** Trace every actor's `(x, y)` trajectory; never let two sprites overlap (`< 0.9` tiles).
  2. **Zero weird walking / gliding:** No diagonal gliding with cardinal sprites, no sliding without step frames, no moonwalking, no mismatched facing vs movement vector.
  3. **Zero awkward PC mannequin presence:** If a scene hits harder without the player standing there like a lamppost (e.g., Ch9 ambush/unmasking Acts I–VI), omit the PC and bring them in naturally afterward.
  4. **Zero MS-Paint VFX:** Never draw smooth anti-aliased circles, ovals, or zigzags in Ruby. Every VFX overlay (fissures, waves, energy beams, shards, embers) MUST be crisp `exact2x` pixel-art sheets (`semi=0`).
  5. **90° Banquet Apex Plates:** Use bespoke side-view `90°` pixel plates (`512×384`) for dramatic impact climaxes (mask shatter, Kyogre pier, dunes beam clash).
  6. **Session restore:** Engine snapshots and restores map, tile, facing, transparency, tone, followers, and BGM on `dispose`.
  7. **Player dynamic identity:** Never hardcode `PLAYER_A` or name the player `"Avery"` — always resolve the player's actual sheet, portrait, and name dynamically.
  8. **Hide map events by NAME, not numeric ID** (story layers shift numeric event IDs!).
  9. **Photosensitive safety:** Guard all flashes, ramps, shakes, and additive VFX bursts.
  10. **Pacing:** End the 0.4s slideshow — let disaster/emotional beats breathe (`2.0–3.2s`), use `240ms` digital-zero silence vacuums (`RMS == 0.0`) before climax impacts, and enact the 6-Beat Pokémon Anime Move Grammar when deploying a Pokémon in a cutscene.

---

## 2. Expressive Dialogue v2 ("Natural Restraint" Standard)
Installed in `plugins/Prismfall Cutscenes/018_ExpressiveDialogue.rb` (hooks `Portrait.open`).
- **0px Static Portraits (Locked):** Portraits sit rock-solid at `(0, 160)` (left) and `(384, 160)` (right). **ZERO** typing lip-sync bob, **ZERO** bounce, **ZERO** slide-jitter. Dim the listener slightly instead.
- **Sparse Earned Emotes:** `AUTO_EMOTE = false`. Use `\pfe[kind]` / `[emote: kind]` (10 B2W2 balloons in `Animations/pf_emote_balloons.png`) **at most `<= 3` times per conversation**, strictly on genuine emotional peaks.
- **Natural Overworld Body Language:** `auto_face = :context` by default (NPCs speaking to each other turn toward each other; an NPC answering the PC keeps facing the PC; the PC is never forcibly turned). Use `pose_<CHAR>.png` (`\pfp[pose]`) and gentle opt-in acts (`\pfa[act]`, `pf_nod`, `pf_step_back`, `pf_turn_away`, `pf_lean_in`).
- **Verbatim Canon Words Only:** NEVER paraphrase, summarize, or reword `story/*.md` scripts (769 rewordings were explicitly rejected!). Put one box per line, use `[name: X]` holds, and play `(bracketed stage directions)` as camera/sound/move-route/emote actions instead of printing literal parenthesized narration boxes.
- **No portrait well pure white:** Soft parchment backing so pale hair and veils read cleanly.

---

## 3. Chapter Opening Cards & Story CGs
- **Chapter Opening Cards (`020_ChapterOpeningCards.rb`):**
  - 23 active cards (`Prologue`–`Ch21` + `:CH23` Ruin Route; no `:CH22` Fallmorn postgame card).
  - **Three centered lines only — NO location subtitle** (`2026-12-01` adopted): Act/Chapter label, Title, Subtitle/Epigraph.
  - **END OF ACT rule (Reuben 2026-11-26):** Keep `END OF ACT` closing cards, drop redundant act-opening cards; always play `END OF ACT` **BEFORE** setting `V101` / `V102` so the next Chapter Card auto-triggers right after.
  - Ruin Route's first event calls `pf_chapter_card(:RUIN)`.
- **Single-Frame Story CGs (`Graphics/Pictures/cg_*.png`, `512×384`):**
  - 20 flagship scenes (`49` plates across Waves 1–4) built as locked-palette `_a → _b` pairs (`MAE < 1.5` static background lock).
  - Keep all critical character anatomy/props **above `y = 288`** so the dialogue box never covers faces/hands.
  - Use **nameless narration boxes** for scene-setting text and **verbatim `story/*.md` dialogue**.
  - **Note:** The CG player plugin (`pf_cg_show` / `pf_cg_swap` / `pf_cg_hide`) is NOT yet built by Claude — all 49 `cg_*` files sit ready on disk awaiting plugin wiring.

---

## 4. Audio Standards & Soundtrack Law
- **Format & Mastering (`tools/audio/master_track.py`):**
  - **Strictly `44.1 kHz Stereo Ogg Vorbis q6`** — **Essentials v21.1 NEVER loads `.mp3`!**
  - Two-pass `loudnorm`: **BGM / Canon Cutscene Score = `-14.0 LUFS`**, **BGS = `-19.5 LUFS`**, **True Peak `<= -1.0 dBTP`** (target `-1.5 dBTP`), zero clipping.
  - Sample-exact `LOOPSTART` / `LOOPLENGTH` tags via `vorbiscomment`, zero-click loop seam (`<= 0.5 dB` jump; always check mono mix too!).
  - **Voice blips (`VoiceTicker`):** Short clips `< 400ms` cannot be measured with EBU R128 gated LUFS (reads `-70 LUFS` artifact); verify audibility with ffmpeg `volumedetect` (`mean ≈ -21 dB`, `peak ≈ -8 dB`).
- **The Soundtrack Law:**
  - **Pokémon battles stay authentic Pokémon / RPG battle music** (0 mismatched anime battle swaps; punchy tempo from `0:00`, zero vocals, zero slow cinematic drag).
  - **Anime OSTs** elevate character walk-ins, towns/safe havens, routes/dungeons, `pf_hangout`, comedy, and dramatic cutscenes — **nothing is wired until Reuben locks his picks**.
- **Mandatory Silence Rules:**
  - **Ch16 Interlude IV (Wenlow's Quiet Ward):** Hard `bgm_cut + bgs_cut` to dead silence from doorway through final gunshot SE (`120f` black hold); grief BGM enters strictly in aftermath.
  - **Ch1 & Ch5 Bleed Veils:** Mandatory 4-second BGM cut to pure `Glassfall Bleed.ogg` + footsteps when stepping barehanded through a Veil.
  - **Ch15 The Hush (Map 808):** Complete silence including battles (`HUSH_MUTES_BATTLES`).
- **CC0 Field Audio (v5):** Use authentic CC0 field recordings (not broadband-noise synth placeholders), verify licences for `docs/CREDITS.md`, and remember `tools/package.sh` does NOT ship `Audio/` automatically (`audio/install_audio.py <game>` installs it).
