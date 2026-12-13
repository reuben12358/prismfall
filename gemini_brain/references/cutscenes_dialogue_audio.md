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
- **Sakuga Combat Engine (`plugins/Prismfall Cutscenes/025_SakugaCombatEngine.rb`):**
  - Extends `017_AdvancedAnimations.rb` for live in-engine anime-sakuga NPC fights and climactic trainer transformations (**ZERO NB3 still slideshows** — live RPG Maker XP tilemap choreography only!).
  - **Reusable Primitives (`SakugaExtensions`):** `MapActor#set_tile`, `dash_afterimage` (`AfterimageGhost` colored flash-step trail), `stamp_ground_scar` (`GroundScar` persistent shattered/crimson floor craters), `attach_aura`/`detach_aura` (`AttachedAura` surging pixel aura pillars), `speedlines!` (radial pixel speedlines), `spawn_pokemon`, `substitution_swap!` (Amenotejikara 1-frame position swap + shatter flash), `impact_frame!` (2-frame high-contrast anime impact flash + hit-stop), `punch_zoom!` (camera impact punch), `eye_cutin!` (sleek horizontal speed-streak anime eye cut-in — NEVER vertical bars), `spawn_slash`, and `cues.tsv` capture logger.
  - **Pixel-Art VFX Kit (`exact2x`, `semi=0`, triple-synced `nlink==1`):** `pf_vfx_sakuga_{speedlines,slash,crater,aura}.png`, `pf_vfx_k5_orbs.png`, `Characters/act_k5_kestrel_unbound.png` (built via `tools/art/build_sakuga_and_k5_sheets.py`).
  - **Live Choreography Examples:** `:CH17_NYX_SAKUGA` (`play_ch17_nyx_vs_meridian_sakuga` on canon Map 433: Nyx's Weavile + Zoroark Illusion Swap vs. Meridian Overclocked Golurk), and `play_k5_overdrive_anim_1` / `_2` (live Map 485/482 Kestrel Unbound animations).
  - **24 Iconic Anime SFX Pack (`audio/gemini_cc0/SE/PF_SFX_*.ogg`, `44.1 kHz Stereo Ogg q6`, `-1.5 dBTP`):** `FireForce_{Boom,Shockwave,Punch}`, `TimeStop`, `TimeResume`, `SpaceScrape`, `TimeSkip`, `DetonateClick`, `StandSummon`, `BlackFlash`, `VoidErase`, `FlashStep_Sonido`, `CeroBeam`, `InstantTransmission`, `AuraBurst`, `UltraStinger`, `WillpowerWave`, `PrecogFlash`, `ArmorHarden`, `TitanLightning`, `EyeLockFlash`, `SwordParry`, `SwordUnsheathe`, `SpatialTear`. Sourced cleanly via `myinstants.com` (never bypassing YouTube bot gates), spectrogram-audited to reject voice/music bleed, and wired into `017_AdvancedAnimations.rb`, `025_SakugaCombatEngine.rb`, `005_Bosses_Effects.rb` (overdrive shield breaks), and `117_Boss_KestrelK5Memory.rb`.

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

---

## 5. Iconic Dialogue Craft & Humanity Standard (2026-12-07 — GEMINI-OWNED)
*Codified from Reuben's explicit ownership directive (2026-12-07) and the Prestige Media Dialogue Study (`research_log.md`, `gemini_recommends/2026-12-07_iconic_dialogue_craft_elevation/PROPOSAL.md`).*
- **Explicit Ownership & Zero-Collision Rollout (Reuben, 2026-12-07):** Gemini owns the **Iconic Dialogue Elevation Pass** (prestige-media craft bible, character voice elevation, iconic lines & human humor/depth across `story/*.md` and map dialogue):
  - **Wave 1 (Immediate — BEFORE Claude stages Ch17+):** `story/36_SCRIPT_CH17.md`–`story/42_SCRIPT_RUIN_KING.md` (Ch17–Ch21, Post-Game, Ruin Route) elevated directly in `story/*.md` before Claude builds `story_ch17..21.py` so Claude stages elevated lines first-time with zero rework.
  - **Wave 2 (Synced after Wave 1):** Ch0–Ch16 (`story/20..35_SCRIPT_*.md`) delivered with exact `old → new` line diff tables so Claude's already-walked `story_early.py` & `story_ch4..16.py` never break an anchor/flag/walk.
  - **Hard Safety Guarantees:** Never alter plot outcomes, switch/variable IDs, choice keys, trainer IDs, battle triggers, item grants, or stage coordinates — strictly spoken lines.
- **North Star — Iconic, Memorable, Human:** Aim for lines that spark a genuine laugh, force a moral rethink, or make the player pause and go *"wow"* — while feeling 100% earned by that character's specific wound, city, and arc.
- **Zero Verbatim Lifting / Zero Box-Ticking:** Study *why* prestige lines hit (*Arcane*, *Andor*, *Frieren*, *Vinland Saga*, *ATLA*, *AoT*, *Breaking Bad/BCS*, *Disco Elysium*, *BG3*, *NieR*, *Mob Psycho*, *FMA:B*), then forge **100% Velmora-native** originals. Never paste famous quotes or force a thesis onto the wrong character.
- **The 8 Core Engines:** (1) Refusal of Permission / Cost of Agency, (2) Villain's Uncomfortably True Thesis, (3) Earned Moral Inversion, (4) Devastating Quiet Understatement, (5) Comedic Deflation Before the Knife, (6) Callback Whose Meaning Flips, (7) Ordinary Human Detail Inside Grand Tragedy, (8) 1-Breath Mic-Drop.
- **RPG-Box Craft Discipline:**
  - **Box rhythm:** `1–2` crisp lines per message box (`<= ~105` chars); zero purple prose, zero bloated speeches. Stop talking the moment the mic-drop lands — never explain the subtext.
  - **Voice Fingerprint Test:** If you swap speaker tags and the line still fits, cut or rewrite it. Voss's linesman-utilitarian precision, Aurelius's imperial amusement, Kestrel's bruised defiance, Juno's stubborn warmth, Corvin's sleepless medical gallows wit, and Mother Gutter's Nadir pragmatism must NEVER collapse into one generic "philosopher voice."
  - **Comedy & Breathing Room:** Obey `story/15_COMEDY.md` — place character-rooted giggles *before* a blow or a full scene *after*, **NEVER** inside No-Jokes Zones (Lowlight aftermath, Ironreach unmasking, Thaw, Fault, Cathedral echo, Interlude IV, Valen's audience, Ch21 hijack onward).


## Sakuga v3, Sparse Authentic SFX & GlitchxCity Deep MIR Standard (2026-12-13)
- **Sakuga v3 Anime Move Standard (`025_SakugaCombatEngine.rb`):**
  - **Custom Anime Move Pose Strips (NO standing-still idle sprites!):** When a Pokémon attacks, switch its `BattlerActor` to a custom hand-drawn `exact2x` pose sheet (`pf_pose_lucario_aurasphere.png`, `pf_pose_gardevoir_moonblast.png`, `pf_pose_garchomp_dragonrush.png`, `pf_pose_golurk_back_attack.png`, etc.) showing authentic anime move choreography (Lucario's cupped-hands Aura Sphere gather → thrust, Gardevoir's Moonblast orb forming directly in front of her, Garchomp's roaring cyan/cobalt Dragon Rush head silhouette, Golurk's Shadow Punch / canon rocket-jet thruster hover / Flash Cannon — **NEVER** DBZ Super Saiyan flames!).
  - **Correct Spatial Facing (`side: :back` vs `:front`):** Pokémon positioned at the bottom facing a northern opponent MUST use `EBDX/Battlers/Back/*.png` (`side: :back`), NEVER facing down toward their own trainer!
  - **Sparse, Accurate Pokémon SFX (NO SFX spam!):** Use authentic Pokémon sounds (`Battle throw`, `Battle recall`, `Cries/<SPECIES>`, Essentials `Anim/*` move SEs); reserve custom anime SFX (`PF_SFX_*`) strictly for 1–2 earned climax impacts per scene.
  - **Motivated VS Cut-Ins ONLY:** Every `anime_cutin!` MUST carry a tactical trainer command bar (`caption:`) ordering the exact move that fires immediately afterward — never pop random unmotivated cut-ins.
  - **Zero Spoken-Text SFX Rule (LOCKED):** NEVER include spoken-word SFX clips (Enuma Elish / `PF_SFX_SpatialTear` permanently purged). **ONLY approved exceptions:** `PF_SFX_MudaMuda.ogg` and `PF_SFX_OraOra.ogg`.
- **GlitchxCity Deep MIR Musicology Standard (`deep_musicology.json`):**
  - **True Highs & Lows + Soulful Composition:** Study Silver GSC Rival v.II (`191 BPM`, `8` unique chords), Corbeau (`199 BPM`, `7.9 dB` RMS swing, `21.4 dB` Sub swing), and Rogue Mega (`173 BPM`). Hold back brightness in Verse 1 (`hi -9 to -6.5 dB`), carve out Pre-Drop lows (`sub -21 dB`), then explode at `~0:45` (`sub +19 dB` AND `hi/air +7 dB` simultaneously!). Use real SoundFont instruments (`MuseScore_General_Full.sf3` + `Red_Zeppelin_4_LV2.sf2`), expressive 2-octave leaping motifs with chromatic passing tones & call-response counter-melodies, and GlitchxCity's signature quarter-note off-beat sidechain bounce (`0.55 → 0.98`).
  - **Game Soundbytes MUST Be Unnoticeable (LOCKED):** NEVER expose game soundbytes to fill dead space! GlitchxCity's ear-candy sits **`-15 to -18 dB` below the full mix**, bandpass-filtered and tucked strictly inside crash/snare transients so it adds subconscious Pokémon DNA without distracting.
  - **Honesty:** Always report audio honestly as measured/spectrogram-audited only (agent cannot hear audio).


## Sakuga v4 Policy, Type-Chart Law, Kestrel v13 OST & Silver K1–K4 Lock (2026-12-13)
- **Natural Cut-In Usage ONLY (LOCKED):** Do NOT spam command cut-ins in every fight! Keep cut-ins ONLY where dramatic showmanship fits naturally (**Ch01 Kaito Exhibition Match** + **Ch20 Kestrel Unbound Overdrive Climax**). **NEVER** force command cut-ins into stealth/ambush or grounded scenes (**Ch17 Nyx**, **Ch05 Valen Spire**, **Ch13 Ilsa vs. Sigrun**, **Ch09B Rowan**, **Ch11 Kyogre**).
- **100% Pokémon Type-Chart Accuracy Law (LOCKED):** NEVER animate a move into an immune type!
  - Ch13 Ilsa vs. Sigrun: Garchomp uses **Steel-type Iron Head** (`2× SE` vs. Fairy Mega Gardevoir, NEVER Dragon Rush into Fairy!) clashing with Mega Gardevoir's **Moonblast** (`2× SE` vs. Dragon).
  - Ch05 Valen Spire: Gallade uses **Night Slash** (Dark `2× SE` vs. Ghost Chandelure) + **Sacred Sword** (Fighting `2× SE` vs. Dark Houndoom; NEVER Psycho Cut into Dark!).
  - Ch11 Kyogre Harbor: Lapras counters Kyogre with **Freeze-Dry** (Ice `2× SE` vs. Water!).
- **Kinetic Sakuga Pacing:** Keep combat crisp and energetic (~30–35% faster than v12's overly slow holds).
- **Kestrel Music Lock (2026-12-13):**
  - **K1–K4 Regular Rival Fights (`[RIVAL_KESTREL]`, Acts I–IV):** **`Battle - Kestrel.ogg`** = **GlitchxCity's Silver GSC Rival v.II Remix** (`-13.6 LUFS`, `-4.2 dBTP`, `LOOPSTART=0`, credited in `docs/CREDITS.md`).
  - **K5 Act V Climactic Finale (`Battle - Kestrel Unbound.ogg`):** Original v13 **8-Movement Anthem** (`compose_kestrel_v13_anthem.py`, 190 BPM `Fm → Gm +2st`, `-13.2 LUFS`, `LRA 7.3 LU`, `seam_diff=0.0`) — built directly on v12 with ZERO copy-paste repetition across all 8 movements (Intro Ostinato, V1, Pre-Drop, Drop 1A, Drop 1B Guitar-vs-Violin Duel + Major Lift, Half-Time V2, 3+3+2 Hemiola Bridge, G-Minor Drop 2A Descant + Neoclassical Shred Drop 2B).
  - **Post-Battle Resolution:** `Mood - Kestrel Dawn.ogg`.


## Kestrel Theme v14 Forensic Lesson (2026-12-13)
- **Root causes of "confusing / repetitive after 0:48" in v12–v13:**
  1. Conditional guitar octave folding (`m - 12 if m > 84 else m`) randomly dropped high melody notes by 12 semitones mid-phrase right at `0:45–0:48` (`MEL_CHORUS` `F6/Eb6/Db6`), making the lead sound broken. **Rule:** ALWAYS transpose lead stems by a fixed octave across the whole track; NEVER conditionally fold individual notes mid-melody!
  2. Unsorted mod-12 pitch classes (`60 + pc`) caused upside-down chord inversions AND a relentless 16th-note (`12.7 notes/s`) bleep-arp loop ran nonstop for 128 bars starting at `0:45.5`. **Rule:** ALWAYS use voice-led ascending chord helpers and NEVER run a continuous 4-note 16th-note arp loop across drops!
  3. Always share ONE `kick_pattern(bar)` function between acoustic drums and EDM sub-kick so double-kicks never clash out of phase.

## Kestrel Theme v15 Spectral Warmth, Seamless Silver Loop & SFX Tiers (LOCKED 2026-12-13)
- **v15 Post-0:45.5 Rebuild (`compose_kestrel_v15_anthem.py`):** Why v14 still felt off for 30–40s after `0:48` — `80.0%` Sub+Bass mud flood, collapsed `5.0%` LowMid (`250–800 Hz`) hole vs. Silver's `21.6%`, `0.414` buzz flatness, narrow `0.51` mono stereo, and repeated `F5→C6→F6→Eb6` openings across V1/Drop1A/Drop1B.
- **Hard Gates for Every Original Battle Drop:** `Sub+Bass <= 68%`, `LowMid (250–800 Hz) >= 15%`, `Pres (2.5–6 kHz) <= 4.5%`, `Flatness <= 0.30`, `Stereo Side >= 0.78`, `-13.2..-13.8 LUFS`, `<= -2.0 dBTP`, `LRA >= 6.5 LU`, `seam_diff == 0.00000` (v15 Drop1A: `59.5%` Sub+Bass, `25.2%` LowMid, `3.4%` Pres, `0.154` Flat, `1.28` Side, `-13.50 LUFS`, `-3.80 dBTP`, `LRA 12.4 LU`, `LOOPSTART=891284 / LOOPLENGTH=7575916`).
- **Seamless Loop Cut (`Battle - Kestrel.ogg`):** Never ship a looping BGM with a trailing fade-out; cut on a phase-locked bar downbeat (`216.08s`, `LOOPSTART=3512760 / LOOPLENGTH=6016168`, `seam_step=0.0203 < nat_step=0.0213`).
- **Claude SFX Loudness Tiers (`master_anime_sfx_pack.py`):** Heavy `-15 LUFS`, Mid `-19 LUFS`, Subtle `-23 LUFS` (all `<= -2.5 dBTP`).
- **No Early Boss Spoilers in Cut-Ins:** Kestrel Overdrive cut-in reads `"No more holding back — this is all I have!"` (never reveal Aegislash before Phase 3).
