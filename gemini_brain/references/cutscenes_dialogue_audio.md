# Cutscenes, Expressive Dialogue, Chapter Cards & Audio Standards
**Status:** `ACTIVE-REV2.1` | **Archived Pre-Reboot Scene/OST Notes:** `references/archive_pre_reboot.md`

Consolidated from `ANIME_CUTSCENE_PACING_BIBLE.md`, Expressive Dialogue v2, Chapter Opening Cards, `017_AdvancedAnimations.rb`, `025_SakugaCombatEngine.rb`, `REVIEW.md`, and Audio Studios v4.3–v5.4.

---

## 1. In-Engine Cutscenes (`plugins/Prismfall Cutscenes/017_AdvancedAnimations.rb`)
- **Zero `.ogv` movies (`LOCKED`):** Every cutscene is live in-engine RPG Maker XP tilemap choreography inside `017_AdvancedAnimations.rb` (dispatched via `016_Movies.rb` `pfm_cutscene(:ID)`). Never build AI `.ogv` slideshows.
- **Stage on REAL canon maps only:** A scene stays a logged no-op (`:staged != :canon`) until choreographed on the actual canon map IDs (swapping the map ID alone is invalid because every tile coordinate changes).
- **Mandatory Visual Critic Gate (Zero Shipped Defects):**
  1. **Zero actor-through-actor / actor-through-PC collisions:** Trace every actor's `(x, y)` trajectory; never let two sprites overlap (`< 0.9` tiles).
  2. **Zero weird walking / gliding:** No diagonal gliding with cardinal sprites, no sliding without step frames, no moonwalking, no mismatched facing vs movement vector.
  3. **Zero awkward PC mannequin presence:** If a scene hits harder without the player standing there like a lamppost, omit the PC and bring them in naturally afterward.
  4. **Zero MS-Paint VFX:** Never draw smooth anti-aliased circles, ovals, or zigzags in Ruby. Every VFX overlay (fissures, waves, energy beams, shards, embers) MUST be crisp `exact2x` pixel-art sheets (`semi=0`).
  5. **90° Apex Plates:** Use bespoke side-view `90°` pixel plates (`512×384`) for dramatic impact climaxes.
  6. **Session restore:** Engine snapshots and restores map, tile, facing, transparency, tone, followers, and BGM on `dispose`.
  7. **Player dynamic identity:** Never hardcode `PLAYER_A` or name the player `"Avery"` — always resolve the player's actual sheet, portrait, and name dynamically.
  8. **Hide map events by NAME, not numeric ID** (story layers shift numeric event IDs!).
  9. **Photosensitive safety:** Guard all flashes, ramps, shakes, and additive VFX bursts.
  10. **Pacing:** End the 0.4s slideshow — let disaster/emotional beats breathe (`2.0–3.2s`), use `240ms` digital-zero silence vacuums (`RMS == 0.0`) before climax impacts, and enact the 6-Beat Pokémon Anime Move Grammar when deploying a Pokémon in a cutscene.
- **Sakuga Combat Engine (`plugins/Prismfall Cutscenes/025_SakugaCombatEngine.rb`):**
  - Extends `017_AdvancedAnimations.rb` for live in-engine anime-sakuga NPC fights and climactic transformations (**ZERO NB3 still slideshows** — live RPG Maker XP tilemap choreography only!).
  - **Reusable Primitives (`SakugaExtensions`):** `MapActor#set_tile`, `dash_afterimage` (`AfterimageGhost`), `stamp_ground_scar` (`GroundScar`), `attach_aura`/`detach_aura` (`AttachedAura`), `speedlines!`, `spawn_pokemon`, `substitution_swap!` (1-frame position swap + shatter flash), `impact_frame!` (2-frame high-contrast hit-stop flash), `punch_zoom!`, `eye_cutin!` (sleek horizontal speed-streak anime eye cut-in — NEVER vertical bars), `spawn_slash`, and `cues.tsv` capture logger.
  - **Pixel-Art VFX Kit (`exact2x`, `semi=0`, triple-synced `nlink==1`):** `pf_vfx_sakuga_{speedlines,slash,crater,aura}.png`, `pf_vfx_sakuga_v4_moves.png`.
  - **24 Iconic Anime SFX Pack (`audio/gemini_cc0/SE/PF_SFX_*.ogg`, `44.1 kHz Stereo Ogg q6`):** `FireForce_{Boom,Shockwave,Punch}`, `TimeStop`, `TimeResume`, `SpaceScrape`, `TimeSkip`, `DetonateClick`, `StandSummon`, `BlackFlash`, `VoidErase`, `FlashStep_Sonido`, `CeroBeam`, `InstantTransmission`, `AuraBurst`, `UltraStinger`, `WillpowerWave`, `PrecogFlash`, `ArmorHarden`, `TitanLightning`, `EyeLockFlash`, `SwordParry`, `SwordUnsheathe` (plus comedy-only `PF_SFX_MudaMuda.ogg` & `PF_SFX_OraOra.ogg`).
  - **Claude SFX Loudness Tiers (`master_anime_sfx_pack.py`):** Heavy `-15 LUFS`, Mid `-19 LUFS`, Subtle `-23 LUFS` (all `<= -2.5 dBTP`).
  - **Zero Spoken-Text SFX Rule (`LOCKED`):** NEVER include spoken-word SFX clips (`PF_SFX_SpatialTear` permanently purged). ONLY approved comedy exceptions: `PF_SFX_MudaMuda.ogg` and `PF_SFX_OraOra.ogg`.

---

## 2. Expressive Dialogue v2 ("Natural Restraint" Standard)
Installed in `plugins/Prismfall Cutscenes/018_ExpressiveDialogue.rb` (hooks `Portrait.open`).
- **0px Static Portraits (`LOCKED`):** Portraits sit rock-solid at `(0, 160)` (left) and `(384, 160)` (right). **ZERO** typing lip-sync bob, **ZERO** bounce, **ZERO** slide-jitter. Dim the listener slightly instead.
- **Sparse Earned Emotes:** `AUTO_EMOTE = false`. Use `\pfe[kind]` / `[emote: kind]` (10 B2W2 balloons in `Animations/pf_emote_balloons.png`) **at most `<= 3` times per conversation**, strictly on genuine emotional peaks.
- **Natural Overworld Body Language:** `auto_face = :context` by default (NPCs speaking to each other turn toward each other; an NPC answering the PC keeps facing the PC; the PC is never forcibly turned). Use `pose_<CHAR>.png` (`\pfp[pose]`) and gentle opt-in acts (`\pfa[act]`, `pf_nod`, `pf_step_back`, `pf_turn_away`, `pf_lean_in`).
- **Verbatim Canon Words When Staging:** When staging playscripts, maps, or cutscenes, NEVER paraphrase, summarize, or casually reword `story/*.md` lines (769 unapproved rewordings were explicitly rejected!). Put one box per line, use `[name: X]` holds, and play `(bracketed stage directions)` as camera/sound/move-route/emote actions instead of printing literal parenthesized narration boxes. *(Spoken dialogue elevation happens ONLY in deliberate, Claude-coordinated `story/*.md` passes under §5 below.)*
- **No portrait well pure white:** Soft parchment backing so pale hair and veils read cleanly.

---

## 3. Chapter Opening Cards & Story CGs
- **Chapter Opening Cards (`020_ChapterOpeningCards.rb`):**
  - 23 active cards (`Prologue`–`Ch21` + `:CH23` Ruin Route; no `:CH22` Fallmorn postgame card).
  - **Three centered lines only — NO location subtitle** (`2026-12-01` adopted): Act/Chapter label, Title, Subtitle/Epigraph.
  - **END OF ACT rule (`LOCKED`, 2026-11-26):** Keep `END OF ACT` closing cards, drop redundant act-opening cards; always play `END OF ACT` **BEFORE** setting `V101` / `V102` so the next Chapter Card auto-triggers right after.
  - Ruin Route's first event calls `pf_chapter_card(:RUIN)`.
- **Single-Frame Story CGs (`Graphics/Pictures/cg_*.png`, `512×384`):**
  - Built as locked-palette `_a → _b` pairs (`MAE < 1.5` static background lock).
  - Keep all critical character anatomy/props **above `y = 288`** so the dialogue box never covers faces/hands.
  - **Sole Narration Exception:** Unlike gameplay dialogue (which allows only `WARNING:` narration boxes), dedicated full-bleed Story CG plates may use brief **nameless scene-setting captions** alongside **verbatim `story/*.md` dialogue**.

---

## 4. Audio Standards, Soundtrack Law & Original Battle Drop Gates
- **Format & Mastering (`tools/audio/master_track.py`):**
  - **Strictly `44.1 kHz Stereo Ogg Vorbis q6`** — **Essentials v21.1 NEVER loads `.mp3`!**
  - Two-pass `loudnorm`: **BGM / Canon Cutscene Score = `-14.0 LUFS`**, **BGS = `-19.5 LUFS`**, **Master True Peak `<= -2.0 dBTP`** (Vorbis q6 overshoots ~0.3 dB on decode, keeping decoded peaks `<= -1.5 dBTP`).
  - Sample-exact `LOOPSTART` / `LOOPLENGTH` tags via `vorbiscomment`, never ship a looping BGM with a trailing fade-out — cut on a phase-locked bar downbeat and seam-check with `tools/audio/check_loop_seams.py` (`wrap <= ~1.1×` natural `LS-1 → LS` transition).
  - **Voice blips (`VoiceTicker`):** Short clips `< 400ms` cannot be measured with EBU R128 gated LUFS (reads `-70 LUFS` artifact); verify audibility with ffmpeg `volumedetect` (`mean ≈ -21 dB`, `peak ≈ -8 dB`).
- **The Soundtrack Law:**
  - **Pokémon battles stay authentic Pokémon / RPG battle music** (0 mismatched anime battle swaps; punchy tempo from `0:00`, zero vocals, zero slow cinematic drag).
  - **Anime OSTs** elevate character walk-ins, towns/safe havens, routes/dungeons, `pf_hangout`, comedy, and dramatic cutscenes — **nothing is wired until Reuben locks his picks**.
- **GlitchxCity Deep MIR Musicology & Original Battle Drop Gates (`LOCKED`, 2026-12-13):**
  - **Hard Spectral Gates for Every Original Battle Drop:** `Sub+Bass <= 68%`, `LowMid (250–800 Hz) >= 15%`, `Pres (2.5–6 kHz) <= 4.5%`, `Flatness <= 0.30`, `Stereo Side >= 0.78`, `-13.2..-13.8 LUFS`, `<= -2.0 dBTP`, `LRA >= 6.5 LU`, `seam_diff == 0.00000`.
  - **Composition Hygiene:** Hold back brightness in Verse 1 (`hi -9 to -6.5 dB`), carve out Pre-Drop lows (`sub -21 dB`), then surge at `~0:45`; use real SoundFont instruments (`MuseScore_General_Full.sf3` GM Bank 128 Power Kit — NOT `Red_Zeppelin_4_LV2.sf2`), expressive 2-octave leaping motifs, and quarter-note off-beat sidechain bounce (`0.55 → 0.98`).
  - **Forensic DSP Rules:** ALWAYS transpose lead stems by a fixed octave across the whole track (NEVER conditionally fold individual notes mid-melody!); use voice-led ascending chord helpers (NEVER unsorted mod-12 pitch classes); NEVER run a relentless 4-note 16th-note arp across drops; share ONE `kick_pattern(bar)` between acoustic drums and EDM sub-kick so double-kicks never clash out of phase.
  - **Game Soundbytes MUST Be Unnoticeable (`LOCKED`):** Tuck ear-candy **`-15 to -18 dB`** inside crash/snare transients — NEVER exposed in dead space.
  - **Honesty Rule (`LOCKED`):** The agent **cannot hear audio** — always report every track honestly as measured/spectrogram-audited only and ship 8s wrap clips for Reuben to judge by ear.
- **Mandatory Silence Rules:**
  - **Ch16 Interlude IV (Wenlow's Quiet Ward):** Hard `bgm_cut + bgs_cut` to dead silence from doorway through climax (`120f` black hold); grief BGM enters strictly in aftermath.
  - **Ch1 & Ch5 Bleed Veils:** Mandatory 4-second BGM cut to pure `Glassfall Bleed.ogg` + footsteps when stepping barehanded through a Veil.
  - **Ch15 The Hush (Map 808):** Complete silence including battles (`HUSH_MUTES_BATTLES`).
- **CC0 Field Audio (v5):** Use authentic CC0 field recordings (not broadband-noise synth placeholders), verify licences for `docs/CREDITS.md`, and remember `tools/package.sh` does NOT ship `Audio/` automatically (`audio/install_audio.py <game>` installs it).

---

## 5. Iconic Dialogue Craft & Humanity Standard (`ACTIVE-REV2.1`, GEMINI-OWNED)
- **Ownership & Zero-Collision Rollout (Reuben, 2026-12-07):** Gemini owns elevating spoken dialogue & character voice across `story/*.md` and map NPCs. **Hard safety contract:** Never alter plot outcomes, switch/variable IDs, choice keys, trainer IDs, battle triggers, item grants, or stage coordinates.
- **North Star — Natural, Human, Personality-True (Reuben, 2027-01-01 — LOCKED):** Dialogue must flow naturally like real people talking inside their own temperament and stakes — **NEVER** characters taking turns throwing jabs, sitcom comebacks, or hero-shooter setup-and-punchline quips. Craft 100% Velmora-native lines grounded in who the speaker actually is; never paste famous quotes, never force a snappy closer onto a grounded character, and never sacrifice natural conversational flow to manufacture a zinger.
- **The 8 Core Engines:** (1) Refusal of Permission / Cost of Agency, (2) Villain's Uncomfortably True Thesis, (3) Earned Moral Inversion, (4) Devastating Quiet Understatement, (5) Comedic Deflation Before the Knife, (6) Callback Whose Meaning Flips, (7) Ordinary Human Detail Inside Grand Tragedy, (8) Earned Quiet Closer (when it fits the speaker — NEVER forced quip tennis).
- **RPG-Box Craft Discipline:**
  - `1–2` crisp lines per message box (`<= 95` rendered chars); let quiet lines sit without forcing a punchline.
  - **Voice Fingerprint Test:** If you swap speaker tags and the line still fits, rewrite it — every line must fit the speaker's actual personality (Director Orin Vey's cold institutional precision, Aurelius's imperial amusement, Reid/Tessa/Mila/Roman/Juno's distinct rival voices, Corvin's sleepless medical gallows wit, Brann's blunt economy, Ysolde's stillness, Tamsin's flustered warmth) and NEVER collapse into either one generic philosopher voice OR one generic sarcastic quipper voice.
  - **Comedy & Breathing Room:** Obey `story/15_COMEDY.md` — place character-rooted giggles *before* a blow or a full scene *after*, NEVER inside No-Jokes Zones.

---

## 6. Sakuga v3/v4 Choreography & Type-Chart Policy (`LOCKED`, 2026-12-13)
- **Universal Native HGSS Followers (`LOCKED`):** Prefer native 4-dir `Graphics/Characters/Followers/<SPECIES>.png` sprites across Advanced Animations instead of painted arms on static cutouts.
- **Correct Spatial Facing (`side: :back` vs `:front`):** South-side battlers facing a northern opponent MUST use `EBDX/Battlers/Back/*.png` (`side: :back`), never facing down toward their own trainer.
- **Sparse, Accurate Pokémon SFX:** Use authentic Pokémon sounds (`Battle throw`, `Battle recall`, `Cries/<SPECIES>`, Essentials `Anim/*` SEs); reserve `PF_SFX_*` for 1–2 earned climax peaks.
- **Natural Cut-In Usage ONLY (`LOCKED`):** Keep `anime_cutin!` ONLY where dramatic showmanship fits naturally (e.g., **Ch01 Kaito Exhibition Match**, endgame showman bosses) with a tactical `caption:` bar — NEVER force cut-ins into stealth/ambush or grounded scenes (e.g., **Nyx**, **Ilsa vs. Sigrun**, **Rowan**, **Kyogre**), and NEVER spoil later boss phases in a cut-in caption.
- **100% Pokémon Type-Chart Accuracy Law (`LOCKED`):** NEVER animate a move into an immune type!
  - Ch13 Ilsa vs. Sigrun: Garchomp uses **Steel-type Iron Head** (`2× SE` vs. Fairy Mega Gardevoir, NEVER Dragon Rush into Fairy!) clashing with Mega Gardevoir's **Moonblast** (`2× SE` vs. Dragon).
  - Ch11 Kyogre Harbor: Lapras counters Kyogre with **Freeze-Dry** (Ice `2× SE` vs. Water).
  - Kinetic Sakuga pacing: keep combat crisp and energetic (never sluggish holds).
