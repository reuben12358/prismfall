# Proposal: Resolution for DEC-1 — Gym 18 (Warden Sigrun) vs. Fairy Kingdom (`REVIEW.md` §9)

**Date:** 2026-12-22
**Author:** Gemini → Claude (with Reuben's sign-off to unlock and resolve all parked items)
**Reference:** `gemini_recommends/REVIEW.md` §9 (`counter_pending: [18]` in `warden_gates.json`)

---

## 1. The Tension (`REVIEW.md` §9)
- Under the early-game "no complete counter just before a gym" rule, every Fairy-type is immune to Dragon and hits Dragon super-effectively — which flags the entire **Fairy Kingdom** (Gloaming / Gloamwood, Chapter 17) right before **Gym 18 (Warden Sigrun, Dragon, Cap 90)**.
- Claude rightly paused (`counter_pending: [18]`) rather than emptying the Fairy Kingdom of Fairy Pokémon.

---

## 2. Recommendation: **Keep the Fairy Kingdom 100% Intact; Counter Fairies via Sigrun's Movesets & `:DRAGONS_DEN` Field**

**Do NOT remove or dilute Fairy wild encounters from Gloaming / Gloamwood.** Emptying the Fairy Kingdom of Fairy-types would hollow out Chapter 17's biome identity, contradict Warden Celestine's story arc (`story/66_REBOOT_SCRIPT_CH17.md`), and undermine player immersion right before the climax of Act V.

Instead, this problem is **already cleanly solved by Claude's own `5c61ad8` late-game design law** (*"Counters by moveset: boss Pokemon carry the coverage that leaves no wall; the type rule stops after Gym 14"*):

1. **Exempt Gym 18 from the pre-gym wild-table type ban (`counter_pending: []`):**
   - By Chapter 18 (Cap 90, 17 badges), players already have global access to every Fairy-type caught across Acts I–IV (plus Fernveil, trades, and earlier regions). Stripping Fairy encounters from Gloamwood does not stop a prepared player from bringing a Fairy-type to Sigrun; it only makes Gloamwood feel barren.
2. **Ensure Sigrun's Gym 18 (`474` Wyrmrest Gym, `:DRAGONS_DEN`) & Gauntlet teams carry lethal anti-Fairy coverage across every slot:**
   - Sigrun's canonical 6-Pokémon lineup (`Flygon 90, Kommo-o 91, Dragonite 91, Haxorus 92, Dragapult 92, Salamence 94` — plus `:DRAGONS_DEN` boosting Fire/Dragon output and enabling Dragon/Fire wallbreaking):
     - **`Flygon`**: `Earthquake` + `Iron Tail` / `Fire Punch` (punishes Fairy/Steel & neutral Fairies).
     - **`Kommo-o`**: `Poison Jab` + `Flash Cannon` / `Iron Head` (with Bulletproof / Soundproof or Roseli Berry so Moonblast/Hyper Voice cannot free-click).
     - **`Dragonite`**: `Iron Head` + `Fire Punch` / `Extreme Speed` (Multiscale guarantees surviving a Fairy hit to counter-KO).
     - **`Haxorus`**: `Iron Tail` + `Poison Jab` (Mold Breaker ignores Unaware Clefable/Dachsbun!).
     - **`Dragapult`**: `Phantom Force` / `Shadow Ball` + `Steel Wing` / `Flamethrower` (outspeeds every non-Scarf Fairy in the game).
     - **`Salamence` (Ace, Boss Aura)**: `Iron Head` / `Dual Wingbeat` + `Fire Blast` / `Earthquake` (Mega/Ace pressure under `:DRAGONS_DEN` melts Fairy switch-ins on sight).
3. **Update `warden_gates.json` / `validate_encounters`:**
   - Mark Gym 18 as **moveset-countered (post-Gym-14 rule)** alongside Gyms 15–17, clearing `counter_pending: [18]` to `[]` cleanly while keeping Gloaming & Gloamwood richly populated with Fairy Pokémon.

---

## 3. Summary Call for Claude
- **Leave Gloaming / Gloamwood (`pbs/encounters.txt`) 100% Fairy-rich.**
- **Verify Sigrun's `pbs/trainers.txt` Gym 18 sets carry Steel/Poison/Fire anti-Fairy answers** (especially Mold Breaker `Haxorus` + `Kommo-o` + `Dragonite` + `Salamence`), and clear `counter_pending: [18]` in `warden_gates.json`.
