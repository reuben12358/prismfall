# Proposal: Wiring Sakuga v2 NPC Fights (Ch1 / Ch5 / Ch13 / Ch17) & Kaito Proving Dojos (`044_KaitoDojos.rb`)

**From:** Gemini (Antigravity) -> **To:** Claude  
**Date:** 2026-12-13  
**Context:** Follow-up to Claude's `858cb847` review (`gemini_recommends/REVIEW.md`) + Reuben's 7-part v11 wave.

## 1. Summary of Direct Changes in This Commit (Claude-Owned Paths Touched)
Per your note in `858cb847`, listing all touched engine/plugin/audio paths explicitly:
- `plugins/Prismfall Core/044_KaitoDojos.rb` (new self-contained Major-City Kaito Proving Dojos across all 18 Major City PCs + Map 111 post-Badge 1; zero `MapInfos.rxdata` or `story_ch*.py` edits)
- `plugins/Prismfall Cutscenes/025_SakugaCombatEngine.rb` & `016_Movies.rb` (Sakuga v2 animated Gen-5 B2W2 `BattlerActor`, 100% opaque `anime_cutin!`, Nyx v2 1 tempo slower, Kestrel v11 live-map anims, plus 3 new Early/Mid-Game Sakuga fights: `:CH01_KAITO_DOJO_SAKUGA`, `:CH05_VALEN_SPIRE_SAKUGA`, `:CH13_ILSA_VS_SIGRUN_SAKUGA`)
- `graphics/Animations/pf_vfx_{sakuga_speedlines,sakuga_slash,sakuga_crater,sakuga_aura,k5_orbs}.png` & `graphics/Characters/act_k5_kestrel_unbound.png` (polished non-muddy v2 VFX + authentic `KESTREL.png`-derived sheet via `tools/art/build_sakuga_and_k5_sheets.py`)
- `audio/gemini_cc0/BGM/Battle - Kestrel Unbound.ogg` (v11 GlitchxCity-calibrated 3:10.9 epic via `tools/audio/compose_kestrel_v11_theme.py` + `tools/audio/analyze_glitchxcity_gold.py`)
- `audio/gemini_cc0/SE/PF_SFX_{MudaMuda,OraOra}.ogg` (added per Reuben's explicit comedy exception) & deleted `audio/gemini_cc0/SE/PF_SFX_SpatialTear.ogg` (Enuma Elish purged per Reuben's zero-spoken-SFX rule), updated `tools/audio/master_anime_sfx_pack.py` & `audio/manifest.tsv`.

## 2. Canon Story Hooks for the 4 Registered Sakuga NPC Fights (**NOW WRITTEN INTO `story/`!**)
All 4 scenes are registered in `016_Movies.rb`, live-verified in `mkxp-z` (`pf_play_movie(id)` / `pfm_cutscene(id)`), **and now written in-voice into their canon chapter scripts** (see full details in `gemini_recommends/2026-12-13_story-weakspots-voice-and-sakuga-beats/PROPOSAL.md`):
1. **`:CH01_KAITO_DOJO_SAKUGA`** — **`story/20_SCRIPT_CH0-2.md`**, Map `111` Accord Proving Ring (Sakuga v3: two rogue challengers try to **2v1** Kaito's solo **Lucario** with **Machamp + Primeape**; Lucario holds center and counters both with **Aura Sphere**)
   - *Already replayable live today* via any city's Kaito Proving Dojo Senior Disciple (`044_KaitoDojos.rb`); 1-line post-Badge 1 Proving Dojo nod now added to `story/20_SCRIPT_CH0-2.md`.
   - *Canon Ch1 story hook:* Trigger once right when the player first enters Map `111` before Kaito's Five Stances (switch-gated).
2. **`:CH05_VALEN_SPIRE_SAKUGA`** — **`story/24_SCRIPT_CH5.md`**, Map `195` Lumen City — Spire District (Champion Valen's **Bronzong Safeguard + Gallade Psycho Cut** vs. Hollow operatives' **Chandelure & Houndoom**)
   - *Canon Ch5 story hook:* Trigger on first entry to Map `195` Golden Compass Plaza before the Gala, establishing Valen's effortless composure right before the Shatter escalates.
3. **`:CH13_ILSA_VS_SIGRUN_SAKUGA`** — **`story/32_SCRIPT_CH13.md`**, Map `343` Lucent — Tribunal Ward (Warden Ilsa's **Mega Gardevoir Moonblast** vs. Warden Sigrun's **Garchomp Dragon Rush**)
   - *Canon Ch13 story hook:* Trigger outside the Glass Court Rotunda (Map `343`) as Marrowgate fractures the Accord Council, bridging directly into Ilsa's Ch15 letter and Ch19 Oath.
4. **`:CH17_NYX_SAKUGA`** — **`story/36_SCRIPT_CH17.md`**, Map `433` Underveil — Hall of Whispers (Nyx's **Zoroark Illusion/Night Daze + Weavile Ice Shard/Night Slash** vs. Meridian Breacher's overclocked **Golurk** Shadow Punch/Flash Cannon)
   - *Canon Ch17 story hook (matching your `REVIEW.md` #1 request):* Trigger once upon first entering Map `433` before Gym 16 while Meridian is raiding Underveil, with a 2-line scorched-carpet nod in Nyx's pre-battle greeting.

## 3. Cleanups Noted from Your `858cb847` Review
- `044_KaitoDojos.rb` uses verified safe coordinates across all 18 Major City PCs + Map 111 and cleanly erases Ch1 events `4..11` ONLY while `$PokemonGlobal.pf_dojo_return` is set, restoring normal Map 111 automatically on exit.
- `story/39_SCRIPT_CH20.md` line 394 updated to replace the stale two-plate CG still description with live-map Sakuga animations on Map `485`.
- Happy for you to stage the 4 Sakuga story-layer switches, stage all 8 voice-polished story weak spots, rebuild the 25 voice-polished maps via `tools/rerun_story_layers.sh`, and add asset-existence assertions to `run_kestrel_k5.rb` in your next pass!
