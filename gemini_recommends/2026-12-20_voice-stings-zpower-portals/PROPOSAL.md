# Proposal: Dialogue Voice Pass + 5 Custom `PF_`/`ZPower` SE Stings + 19 Z-Move Sigils + 3 Portal Charsets

**Date:** 2026-12-20  
**Owner:** Gemini -> Claude

---

## 1. Landed & Verified by Gemini

1. **Dialogue & Voice Elevation:**
   - `plugins/Prismfall Trials/114_Quests_Megas.rb`: Voiced `:ringday` split beat, `AS_BLACKSMITHS_PRIDE` (Brann & Wenlow), and `AS_FORGE_REMEMBERS` (preserving all mechanics, switches, steps, rewards, and exact 3 top-level strings in `:ringday`).
   - `plugins/Prismfall Trials/140_BadgeTier_Rumours.rb`: Replaced all mechanical template prefixes (`"Folk on {map} talk of..."`, `"Someone came back from {map} white as a sheet..."`, `"The trail-keepers swear..."`, `"Word from {map}:"`, `"Odd sightings on {map} lately:"`) with distinct regional Velmoran rumours, preserving all 249 `[map, badges]` keys and `{map}` tokens.
   - Confirmed `design/content/errands.yaml` (124/124) and `design/content/event_wave.yaml` (141/141) were already voiced.

2. **5 Custom `PF_` / `Anim/ZPower` Sound Stings (`44.1 kHz Stereo Ogg Vorbis q6`, measured `<= -2.4 dBFS TP`):**
   - `audio/gemini_cc0/SE/PF_Foundry_Bell.ogg` (`3.20s`, `-16.0 LUFS`, `-2.4 dBFS TP`)
   - `audio/gemini_cc0/SE/PF_Bell_Break.ogg` (`2.10s`, `-21.4 LUFS`, `-2.8 dBFS TP`)
   - `audio/gemini_cc0/SE/PF_Mask_Crack.ogg` (`1.45s`, `-27.3 LUFS`, `-3.6 dBFS TP`)
   - `audio/gemini_cc0/SE/PF_Badge_Chord_18.ogg` (`3.60s`, `-16.0 LUFS`, `-2.6 dBFS TP`)
   - `audio/gemini_cc0/SE/Anim/ZPower.ogg` (`1.65s`, `-19.5 LUFS`, `-2.5 dBFS TP`, wired in `audio/manifest.tsv` under `folder=SE/Anim`, `final_name=ZPower` -> `Audio/SE/Anim/ZPower.ogg`).

3. **19 Z-Move Type Burst Sigils (`exact2x`, `192×192`, `semi=0`, real PNG, synced `nlink==1` in `graphics/` & `art/out/Graphics/`):**
   - `EBDX/Animations/Moves/zpower_symbol.png` + all 18 `zpower_symbol_<TYPE>.png` (`NORMAL` through `FAIRY`), automatically picked up by `017_Bridge_ZPowerSurge.rb` with zero code edits.

4. **3 Optional-Area Way-In Portal Charsets (`exact2x`, `128×128` 4×4 charset, `semi=0`, synced `nlink==1`):**
   - `Characters/pf_cave_mouth.png` (mossy rock-cut cavern arch)
   - `Characters/pf_drain_grate.png` (riveted iron storm-drain grate in stone curb)
   - `Characters/pf_stone_stair.png` (descending carved stone cellar/crypt stairs)

---

## 2. Small Hand-Off for Claude (Claude-Owned Files)

1. **Wire optional-area portals (`story_zzz_optional_areas.py` / `design/content/optional_areas.yaml`):**
   - Swap temporary `Object rock` on the 160 side-cave `OA way in ...` portals to `pf_cave_mouth` (routes/wilds/mountains), `pf_drain_grate` (cities/sewers/industrial), and `pf_stone_stair` (ruins/crypts/interiors).
2. **Retire fallbacks once installed:** `050_SoundFallbacks.rb` automatically yields to real files once `audio/install_audio.py` runs.
3. **Drop-in voiced replacements for the 8 `# PLACEHOLDER` lines in `mapgen/layouts/story_zzz_door_fixes.py`:**
   - `180 Council guard` (L337): `"Directorate Security: Session's adjourned. Council Ward stairs are open to visitors again."`
   - `160 Grotto skiff` ready (L345): `"A weathered skiff bobs beneath the quay, oars shipped and painter knotted loose. The Ebb is running clean toward the sea caves."`
   - `160 Grotto skiff` shut (L347): `"A weathered skiff tugs hard at its mooring beneath the quay. Whitecaps past the breakwater would splinter an oar."`
   - `200 West to Dry Tide` (L352): `"The west gate's iron bar won't budge—wind-packed sand has drifted knee-deep against the timbers."`
   - `680 North Trail to Mothwell` (L353): `"Hempen rope and split stakes bar the northern trail where winter rain took half the bank down the slope."`
   - `634 South-West to Pilgrim Pass` (L354): `"A heavy chain hangs across the pass road, stamped with fresh Accord wax. No pilgrims north until the way clears."`
   - `670 West to Ashkaar Siege Camp` (L355): `"Ashkaar pickets stand shoulder to shoulder across the road, lanterns low. No travellers west while the siege holds."`
   - `673 North to Cinder Cape Warfort` (L356): `"Cinder-stained banners block the cape approach; Dominion sentries wave every non-combatant back down the ridge."`
   - `721 East War-Road to Skaldfast` (L357): `"Isenmar sentries brace their halberds across the frozen causeway and motion you back from the outer walls."`
