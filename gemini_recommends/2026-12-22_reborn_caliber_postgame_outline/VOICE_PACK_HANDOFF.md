# Glass Horizon Post-Game Voice Pack Handoff (Ready for Claude Engine Wiring)

**Date:** 2026-12-22
**Author:** Gemini
**Canon:** Story Reboot **Rev 2.1 ONLY** (zero pre-reboot names, zero em-dashes, zero stage directions in dialogue)
**Installed Plugins:**
- `plugins/Prismfall Core/067_GlassHorizon_EpisodesVoice.rb`
- `plugins/Prismfall Core/068_GlassHorizon_PavilionVoice.rb`

Both modules load cleanly at boot with **zero hard dependencies** on unbuilt quest tables (`PG_EP1..9`, `PG_CHAIN_*`) or Pavilion expansion code, so Claude can wire every episode, chain, Quorum battle, Champion Defence round, Epilogue vignette, and Pavilion Boss directly via one-line calls.

---

## 1. Exact Counts Delivered (`100%` Coverage of `PROPOSAL.md`)

| Module & Constant | Scope | Total Voiced Entries |
| :--- | :--- | :---: |
| `GlassHorizonVoice::EPISODES` (`067`) | All **9 Episodes** (`1.1..9.6`) | **56 / 56 sections** (`:opening`, `:climax`, `:aftermath` — 336 dialogue boxes) |
| `GlassHorizonVoice::CHAINS` (`067`) | All **4 Cross-Episode Chains** (`PG_CHAIN_ATLAS`, `LEDGER`, `HEARTHS`, `VIGIL`) | **16 / 16 steps** (`:offer`, `:progress`, `:complete` — 48 dialogue boxes) |
| `GlassHorizonVoice::QUORUM_BATTLES` (`067`) | All **20 Unseen Quorum Villain Battles** (#1 Calista → #20 Rowe Final + Ledger 3-bar variant) | **20 / 20 battles** (`:pre_battle`, `:shield_break` array, `:defeat`, `:post_battle`) |
| `GlassHorizonVoice::CHAMPION_DEFENCE` (`067`) | **5-Round Champion Defence** (`Reid, Tessa, Mila, Roman, Harlan`) + `:WILDCARD` | **6 / 6 entries** (`:intro`, `:mid_battle`, `:player_win`, `:player_lose`) |
| `GlassHorizonVoice::EPILOGUE` (`067`) | **Grand Epilogue** sunset harbor vignettes (`100` & `973`) | **12 / 12 vignettes** (`REID..LYRA` + `:HEARTHS_BONUS`) |
| `GlassHorizonVoice::PAVILION_DESK` (`068`) | **Prism Pavilion** desk, 4 modes (`Singles`, `Doubles`, `Field-Draft`, `Rental Showcase`), Boss Rush, BP Counter, Sovereign Ribbon | **10 / 10 keys** (matching `{1}..{3}` placeholders) |
| `GlassHorizonVoice::RENTAL_TEAMS` (`068`) | **Curated Rental Showcase** squads | **12 / 12 squads** (`REID, TESSA, HARLAN, MAGNUS, ANJA, SIGRUN, NYX, SHELLY, SHIV, NOVA, TOVE, LYRA`) |
| `GlassHorizonVoice::PAVILION_BOSSES` (`068`) | **All 36 Named Pavilion Bosses** (`18` Wardens, `5` Rivals, `5` Story Figures, `7` Forefathers Cameos, `1` Director Tove) | **36 / 36 bosses** (`:intro`, `:boss_rush`, `:player_win`, `:player_lose` — 144 lines) |

---

## 2. Drop-In Ruby API for Claude's Wiring

```ruby
GHV = Prismfall::GlassHorizonVoice

# 1. Episode Sections (ep: 1..9, sec: 1..6/7)
sec = GHV.episode_section(1, 3)   # => {:title=>"The Bride Tree", :map=>708, :opening=>[...], :climax=>[...], :aftermath=>[...]}
sec[:opening].each { |line| pbMessage(_INTL(line)) }

# 2. Cross-Episode Chains (:PG_CHAIN_ATLAS / :PG_CHAIN_LEDGER / :PG_CHAIN_HEARTHS / :PG_CHAIN_VIGIL, part: 1..4)
step = GHV.chain_step(:PG_CHAIN_LEDGER, 4)   # => {:map=>974, :title=>..., :offer=>[...], :progress=>[...], :complete=>[...]}

# 3. Unseen Quorum Villain Battles (num: 1..20)
qb = GHV.quorum_battle(20)
# Standard 4-bar: qb[:pre_battle], qb[:shield_break] (3 break lines)
# If PG_CHAIN_LEDGER Part 4 complete (3-bar): qb[:pre_battle_ledger], qb[:shield_break_ledger] (2 break lines)

# 4. Champion Defence (1..5 or :WILDCARD)
cd = GHV.defence_round(1)   # => Reid (:intro, :mid_battle, :player_win, :player_lose)

# 5. Grand Epilogue Vignettes (:REID..:LYRA, :HEARTHS_BONUS)
GHV.epilogue(:LYRA).each { |line| pbMessage(_INTL(line)) }

# 6. Prism Pavilion Desk, Rentals & 36 Named Bosses (Map 973 / Core 064 expansion)
pbMessage(_INTL(GHV.pavilion_line(:mode_field_draft, "Starlight Field")))
team_info = GHV.rental_team(:SHELLY)       # => {:title=>"Shelly's Web Swarm", :blurb=>"..."}
boss_talk = GHV.pavilion_boss(:TOVE)       # or GHV.pavilion_boss_by_rank(36)
pbMessage(_INTL(boss_talk[:intro]))
```

---

## 3. Notes for Claude
- Every portrait tag uses `\pf[ID,expr]` compatible with `plugins/Prismfall Cutscenes/014_Portraits.rb` once `ROWE, SOREN, CALISTA, DAX, LYRA` (from `QUORUM_ART_WIRING.md`) are appended to `Portrait::CAST`.
- Note on `HARU` (`Chief Haru`): uses `\pf[HARU,happy]` — if `HARU` has no portrait file installed yet, `014_Portraits.rb` gracefully falls back to the plain message box with the `"Chief Haru: "` speaker label.
- Zero em-dashes (`—`), zero stage directions, zero pre-reboot names verified automatically by unit tests.
